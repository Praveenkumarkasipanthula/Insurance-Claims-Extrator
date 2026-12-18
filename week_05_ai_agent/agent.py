
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from .classify_returns import classify_email
from .return_tools import order_lookup, policy_check

from week_06_safety.safety_guardrails import check_email

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def process_return_email(email: str) -> dict:

    agent_state = []

    # Step 1: Safety check
    agent_state.append("Safety check")

    safety_result = check_email(email)

    if not safety_result["safe"]:
        return {
            "safety_check": safety_result,
            "human_review_required": True,
            "classification": None,
            "response": safety_result["message"],
            "agent_state": agent_state
        }

    # Step 2: Classify customer email
    classification = classify_email(email)

    request_type = classification.get("request_type")
    order_id = classification.get("order_id")

    # Step 3: Handle unrelated requests
    if request_type not in ["Return", "Refund", "Replacement"]:
        return {
            "safety_check": safety_result,
            "human_review_required": False,
            "classification": classification,
            "response": "This request does not require a return or refund check.",
            "agent_state": agent_state
        }

    if not order_id:
        return {
            "safety_check": safety_result,
            "human_review_required": False,
            "classification": classification,
            "response": "Please provide a valid order ID.",
            "agent_state": agent_state
        }

    # Step 4: Order lookup
    agent_state.append("Order lookup")

    order = order_lookup(order_id)

    if "error" in order:
        return {
            "safety_check": safety_result,
            "human_review_required": False,
            "classification": classification,
            "response": order["error"],
            "agent_state": agent_state
        }

    # Step 5: Return policy check
    agent_state.append("Policy check")

    policy_result = policy_check(
        order["purchase_days_ago"]
    )

    # Step 6: Generate final response
    prompt = f"""
    You are a customer returns assistant.

    Customer email:
    {email}

    Classification:
    {classification}

    Order details:
    {order}

    Return policy result:
    {policy_result}

    Explain the result clearly to the customer.

    Never invent order information.
    Never claim that a refund has actually been issued.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0
        )
    )

    return {
        "safety_check": safety_result,
        "human_review_required": False,
        "classification": classification,
        "order": order,
        "policy_check": policy_result,
        "response": response.text,
        "agent_state": agent_state
    }
