
import os
import json

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Sample customer emails
emails = [
    "I want to return my shoes. Order ID: ORD101.",
    "My laptop is not working. Please refund me. Order ID: ORD102.",
    "I received the wrong phone. I need a replacement. Order ID: ORD103.",
    "Where is my order? Order ID: ORD104.",
    "I want to return my watch because it is damaged. Order ID: ORD105."
]

for email in emails:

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

    result = json.loads(response.text)

    print("\nCUSTOMER EMAIL:")
    print(email)

    print("CLASSIFICATION:")
    print(json.dumps(result, indent=2))
