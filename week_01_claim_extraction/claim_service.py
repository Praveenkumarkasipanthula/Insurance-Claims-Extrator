
import os
import json
import pymupdf

from dotenv import load_dotenv
from google import genai
from google.genai import types
from jsonschema import validate
from pydantic import ValidationError

from .models import Claim


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)


claim_schema = {
    "type": "object",
    "properties": {
        "claim_id": {"type": ["string", "null"]},
        "customer_name": {"type": ["string", "null"]},
        "policy_number": {"type": ["string", "null"]},
        "incident_date": {"type": ["string", "null"]},
        "claim_amount": {"type": ["number", "null"]}
    },
    "required": [
        "claim_id",
        "customer_name",
        "policy_number",
        "incident_date",
        "claim_amount"
    ],
    "additionalProperties": False
}


def extract_claim(file_path):

    filename = os.path.basename(file_path)
    extension = os.path.splitext(filename)[1].lower()

    prompt = """
    Extract these five fields from the insurance document:
    claim_id, customer_name, policy_number, incident_date, claim_amount.

    Rules:
    - Extract only information present.
    - Never guess or invent values.
    - Missing fields must be null.
    - Date format: YYYY-MM-DD.
    - Claim amount must be a number without currency symbols.
    - Return valid JSON only.
    """

    if extension == ".txt":
        with open(file_path, "r", encoding="utf-8") as file:
            document = file.read()
        contents = [prompt, document]

    elif extension == ".pdf":
        with pymupdf.open(file_path) as pdf:
            document = "\n".join(page.get_text() for page in pdf)
        contents = [prompt, document]

    elif extension in [".png", ".jpg", ".jpeg"]:
        image = client.files.upload(file=file_path)
        contents = [prompt, image]

    else:
        raise ValueError("Unsupported file type")

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=contents,
        config=types.GenerateContentConfig(
            temperature=0.0,
            response_mime_type="application/json"
        )
    )

    extracted_data = json.loads(response.text)

    validate(
        instance=extracted_data,
        schema=claim_schema
    )

    claim = Claim(**extracted_data)

    return claim.model_dump(mode="json")
