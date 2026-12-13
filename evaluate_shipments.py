
import sqlite3

test_cases = [
    ("Total shipments", "SELECT COUNT(*) FROM shipments", 10),
    ("Delivered shipments", "SELECT COUNT(*) FROM shipments WHERE status COLLATE NOCASE = 'Delivered'", 6),
    ("Delayed shipments", "SELECT COUNT(*) FROM shipments WHERE status COLLATE NOCASE = 'Delayed'", 4),
    ("Hyderabad origin", "SELECT COUNT(*) FROM shipments WHERE origin COLLATE NOCASE = 'Hyderabad'", 2),
    ("Chennai destination", "SELECT COUNT(*) FROM shipments WHERE destination COLLATE NOCASE = 'Chennai'", 2),
    ("Average delivery days", "SELECT AVG(delivery_days) FROM shipments", 3.3),
    ("Maximum delivery days", "SELECT MAX(delivery_days) FROM shipments", 6),
    ("Minimum delivery days", "SELECT MIN(delivery_days) FROM shipments", 1),
    ("Shipments over 3 days", "SELECT COUNT(*) FROM shipments WHERE delivery_days > 3", 4),
    ("Shipments within 2 days", "SELECT COUNT(*) FROM shipments WHERE delivery_days <= 2", 4),
    ("Mumbai origin", "SELECT COUNT(*) FROM shipments WHERE origin COLLATE NOCASE = 'Mumbai'", 2),
    ("Delhi origin", "SELECT COUNT(*) FROM shipments WHERE origin COLLATE NOCASE = 'Delhi'", 2),
    ("Bangalore destination", "SELECT COUNT(*) FROM shipments WHERE destination COLLATE NOCASE = 'Bangalore'", 2),
    ("Hyderabad destination", "SELECT COUNT(*) FROM shipments WHERE destination COLLATE NOCASE = 'Hyderabad'", 2),
    ("Delivered average days", "SELECT AVG(delivery_days) FROM shipments WHERE status COLLATE NOCASE = 'Delivered'", 13 / 6),
    ("Delayed average days", "SELECT AVG(delivery_days) FROM shipments WHERE status COLLATE NOCASE = 'Delayed'", 5),
    ("Shipments taking 3 days", "SELECT COUNT(*) FROM shipments WHERE delivery_days = 3", 2),
    ("Shipments taking 5 days", "SELECT COUNT(*) FROM shipments WHERE delivery_days = 5", 2),
    ("Fastest shipment days", "SELECT MIN(delivery_days) FROM shipments", 1),
    ("Slowest shipment days", "SELECT MAX(delivery_days) FROM shipments", 6)
]

conn = sqlite3.connect("file:shipments.db?mode=ro", uri=True)
cursor = conn.cursor()

passed = 0

for question, sql, expected in test_cases:
    cursor.execute(sql)
    actual = cursor.fetchone()[0]

    if isinstance(expected, float):
        success = actual is not None and abs(actual - expected) < 0.01
    else:
        success = actual == expected

    if success:
        passed += 1
        status = "PASS"
    else:
        status = "FAIL"

    print(f"{status}: {question} | Expected: {expected} | Actual: {actual}")

conn.close()

print("\nEVALUATION SUMMARY")
print("Total questions:", len(test_cases))
print("Passed:", passed)
print("Failed:", len(test_cases) - passed)
print("Accuracy:", round(passed / len(test_cases) * 100, 2), "%")
