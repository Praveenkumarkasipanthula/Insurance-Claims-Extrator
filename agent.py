
import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types

from return_tools import order_lookup, policy_check

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Track what the agent does
agent_state = []


# Tool 1: Order lookup
def lookup_order(order_id: str) -> dict:
    """Look up an order using its order ID."""
    agent_state.append("Order lookup")

    for attempt in range(2):
        try:
            return order_lookup(order_id)
        except Exception as error:
            if attempt == 1:
                return {"error": str(error)}

    return {"error": "Order lookup failed"}


# Tool 2: Return policy check
def check_return_policy(purchase_days_ago: int) -> dict:
    """Check whether an order is within the 10-day return window."""
    agent_state.append("Policy check")

    for attempt in range(2):
        try:
            return policy_check(purchase_days_ago)
        except Exception as error:
            if attempt == 1:
                return {"error": str(error)}

    return {"error": "Policy check failed"}


# Five customer scenarios
emails = [
    "I want to return my shoes. Order ID: ORD101.",
    "My laptop is not working. Please refund me. Order ID: ORD102.",
    "I received the wrong phone. I need a replacement. Order ID: ORD103.",
    "Where is my order? Order ID: ORD104.",
    "I want to return my watch because it is damaged. Order ID: ORD105."
]


for email in emails:

    agent_state.clear()

    print("\n" + "=" * 50)
    print("CUSTOMER EMAIL:")
    print(email)

    prompt = f"""
    You are a customer returns assistant.

    Understand the customer's request.

    If the customer asks for a return, refund, or replacement:

    1. Call lookup_order using the order ID.
    2. If the order is found, call check_return_policy
       using the purchase_days_ago value from the order.
    3. Use the tool results to explain whether the order
       is within the return window.

    If the request is unrelated to returns, answer appropriately.

    Never invent order information.
    Never claim that a refund has actually been issued.
    The return policy only checks the 10-day return window.

    Customer email:
    {email}
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0,
                tools=[
                    lookup_order,
                    check_return_policy
                ],
                automatic_function_calling=(
                    types.AutomaticFunctionCallingConfig(
                        maximum_remote_calls=4
                    )
                )
            )
        )

        print("\nAGENT RESPONSE:")
        print(response.text)

        print("\nAGENT STATE:")
        print(agent_state)

    except Exception as error:
        print("\nAGENT ERROR:")
        print(error)
