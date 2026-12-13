
import sqlite3
from datetime import date

conn = sqlite3.connect("file:shipments.db?mode=ro", uri=True)
cursor = conn.cursor()

# Calculate shipment metrics
cursor.execute("SELECT COUNT(*) FROM shipments")
total = cursor.fetchone()[0]

cursor.execute("""
SELECT COUNT(*) FROM shipments
WHERE status COLLATE NOCASE = 'Delivered'
""")
delivered = cursor.fetchone()[0]

cursor.execute("""
SELECT COUNT(*) FROM shipments
WHERE status COLLATE NOCASE = 'Delayed'
""")
delayed = cursor.fetchone()[0]

cursor.execute("SELECT AVG(delivery_days) FROM shipments")
average_days = cursor.fetchone()[0]

# Find delayed shipments
cursor.execute("""
SELECT shipment_id, origin, destination, delivery_days
FROM shipments
WHERE status COLLATE NOCASE = 'Delayed'
""")
delayed_shipments = cursor.fetchall()

conn.close()

delivery_rate = delivered / total * 100 if total else 0
delay_rate = delayed / total * 100 if total else 0

# Identify an unusual pattern
if delay_rate > 30:
    anomaly = "Warning: Delay rate is unusually high."
else:
    anomaly = "No unusually high delay rate detected."

# Generate report
report = f"""
WEEKLY FREIGHT REPORT
Date: {date.today()}

1. SHIPMENT SUMMARY
Total shipments: {total}
Delivered shipments: {delivered}
Delayed shipments: {delayed}

2. PERFORMANCE METRICS
Delivery rate: {delivery_rate:.2f}%
Delay rate: {delay_rate:.2f}%
Average delivery time: {average_days:.2f} days

3. ANOMALY DETECTION
{anomaly}

4. DELAYED SHIPMENTS
"""

for shipment in delayed_shipments:
    report += (
        f"\n{shipment[0]}: {shipment[1]} to {shipment[2]}, "
        f"{shipment[3]} days"
    )

# Save report
with open("weekly_freight_report.txt", "w") as file:
    file.write(report)

print(report)
print("\nReport saved as weekly_freight_report.txt")
