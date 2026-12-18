
# Store completed refund request IDs
processed_refunds = set()


def process_refund(request_id, amount, approved=False):

    # Check for duplicate requests
    if request_id in processed_refunds:
        return "Duplicate request! Refund already processed."

    # Require human approval for refunds above ₹10,000
    if amount > 10000 and not approved:
        return "Waiting for human approval."

    # Simulate refund processing
    processed_refunds.add(request_id)

    return f"Refund of Rs.{amount} processed successfully."


if __name__ == "__main__":

    print("TEST 1:")
    print(process_refund("REF101", 5000))

    print("\nTEST 2:")
    print(process_refund("REF102", 80000))

    print("\nTEST 3:")
    print(process_refund("REF102", 80000, approved=True))

    print("\nTEST 4:")
    print(process_refund("REF102", 80000, approved=True))
