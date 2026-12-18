
import sqlite3

conn = sqlite3.connect("shipments.db")
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM shipments")
total = cursor.fetchone()[0]

cursor.execute("""
SELECT COUNT(*) FROM shipments
WHERE status COLLATE NOCASE = 'delivered'
""")
delivered = cursor.fetchone()[0]

cursor.execute("""
SELECT COUNT(*) FROM shipments
WHERE status COLLATE NOCASE = 'delayed'
""")
delayed = cursor.fetchone()[0]

cursor.execute("SELECT AVG(delivery_days) FROM shipments")
average_days = cursor.fetchone()[0]

delivery_rate = (delivered / total) * 100
delay_rate = (delayed / total) * 100

print("WEEKLY SHIPMENT METRICS")
print("-----------------------")
print("Total shipments:", total)
print("Delivered:", delivered)
print("Delayed:", delayed)
print("Delivery rate:", round(delivery_rate, 2), "%")
print("Delay rate:", round(delay_rate, 2), "%")
print("Average delivery time:", round(average_days, 2), "days")

conn.close()
