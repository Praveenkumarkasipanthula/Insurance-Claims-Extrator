
import os
import json

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def classify_email(email: str) -> dict:

    prompt = f"""
    Read the customer email and extract:

    1. request_type: Return, Refund, Replacement, or Other
    2. order_id
    3. reason

    If information is missing, use null.
    Do not invent information.

    Return valid JSON only.

    Customer email:
    {email}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "temperature": 0.0,
            "response_mime_type": "application/json"
        }
    )

    return json.loads(response.text)
