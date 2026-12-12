
import os
import json
import pymupdf

from models import Claim

from dotenv import load_dotenv
from google import genai
from google.genai import types

from jsonschema import validate
from jsonschema.exceptions import ValidationError as JSONSchemaValidationError
from pydantic import ValidationError as PydanticValidationError


# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)


# Folder containing sample documents
folder = "sample_documents"

# Folder to store extracted results
output_folder = "extracted_data"
os.makedirs(output_folder, exist_ok=True)

# Store extracted claim results
extracted_results = {}


# JSON Schema for claim data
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


# Gemini extraction instructions
prompt = """
Extract these five fields from the insurance document:

1. claim_id
2. customer_name
3. policy_number
4. incident_date
5. claim_amount

Rules:
- Extract only information present in the document.
- Never guess or invent values.
- If a field is missing, return null.
- Return valid JSON only.
- Format incident_date as YYYY-MM-DD.
- Format claim_amount as a number only.
- Remove currency symbols and currency codes from claim_amount.
"""


# Process all documents
for filename in sorted(os.listdir(folder)):

    if not filename.lower().endswith((".txt", ".pdf", ".png", ".jpg", ".jpeg")):
        continue

    print("\nProcessing:", filename)

    file_path = os.path.join(folder, filename)

    # Read TXT file
    if filename.lower().endswith(".txt"):

        with open(file_path, "r", encoding="utf-8") as file:
            document = file.read()

        contents = [prompt, document]

    # Read PDF file
    elif filename.lower().endswith(".pdf"):

        pdf = pymupdf.open(file_path)

        document = ""

        for page in pdf:
            document += page.get_text()

        pdf.close()

        contents = [prompt, document]

    # Read image file
    else:

        image = client.files.upload(file=file_path)

        contents = [prompt, image]

    # Send content to Gemini
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=contents,
            config=types.GenerateContentConfig(
                temperature=0.0,
                response_mime_type="application/json"
            )
        )

    except Exception as error:
        print("\nGEMINI API ERROR:")
        print(error)

        print("Skipping this document. You can retry it later.")

        print("\n" + "-" * 40)
        continue

    # Display extracted information
    print("\nEXTRACTED CLAIM DATA:")
    print(response.text)

    # Convert JSON text into Python dictionary
    try:
        extracted_data = json.loads(response.text)

    except (json.JSONDecodeError, TypeError) as error:
        print("\nJSON PARSING FAILED:")
        print(error)

        print("\nSkipping validation for this document.")

        print("\n" + "-" * 40)
        continue

    # JSON Schema validation
    print("\nJSON SCHEMA VALIDATION:")

    try:
        validate(
            instance=extracted_data,
            schema=claim_schema
        )

        print("PASSED - JSON structure is correct.")

    except JSONSchemaValidationError as error:
        print("FAILED - JSON Schema validation failed.")
        print(error.message)

        print("\nSkipping Pydantic validation for this document.")

        print("\n" + "-" * 40)
        continue

    # Pydantic validation
    print("\nPYDANTIC VALIDATION:")

    try:
        claim = Claim(**extracted_data)

        print("PASSED - Claim data is valid.")

        print("\nVALIDATED CLAIM:")
        print(claim.model_dump())

        # Store extracted claim data
        claim_key = os.path.splitext(filename)[0]

        extracted_results[claim_key] = extracted_data

    except PydanticValidationError as error:
        print("FAILED - Pydantic validation failed.")
        print(error)

    # Display token usage
    print("\nTOKEN USAGE:")
    print(response.usage_metadata)

    print("\n" + "-" * 40)


# Save extracted results inside extracted_data folder
output_path = os.path.join(output_folder, "extracted_results.json")

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(extracted_results, file, indent=4)

print("\nEXTRACTED RESULTS SAVED SUCCESSFULLY!")
print("File:", output_path)
