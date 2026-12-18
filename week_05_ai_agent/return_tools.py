
# Sample order database
orders = {
    "ORD101": {
        "product": "Shoes",
        "purchase_days_ago": 3,
        "status": "Delivered"
    },
    "ORD102": {
        "product": "Laptop",
        "purchase_days_ago": 5,
        "status": "Delivered"
    },
    "ORD103": {
        "product": "Phone",
        "purchase_days_ago": 12,
        "status": "Delivered"
    },
    "ORD104": {
        "product": "Headphones",
        "purchase_days_ago": 2,
        "status": "Delivered"
    },
    "ORD105": {
        "product": "Watch",
        "purchase_days_ago": 7,
        "status": "Delivered"
    }
}


# Tool 1: Look up order details
def order_lookup(order_id):

    order = orders.get(order_id)

    if order is None:
        return {"error": "Order not found"}

    return {
        "order_id": order_id,
        **order
    }


# Tool 2: Check return policy
def policy_check(purchase_days_ago):

    return_window = 10

    if purchase_days_ago <= return_window:
        return {
            "eligible": True,
            "message": "Order is within the 10-day return window."
        }

    return {
        "eligible": False,
        "message": "Order is outside the 10-day return window."
    }


# Test both tools only when this file runs directly
if __name__ == "__main__":

    print("ORDER LOOKUP:")
    order = order_lookup("ORD102")
    print(order)

    print("\nPOLICY CHECK:")

    if "error" not in order:
        result = policy_check(order["purchase_days_ago"])
        print(result)
