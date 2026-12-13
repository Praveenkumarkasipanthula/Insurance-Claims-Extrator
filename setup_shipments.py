
import sqlite3

conn = sqlite3.connect("shipments.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS shipments (
    shipment_id TEXT PRIMARY KEY,
    origin TEXT,
    destination TEXT,
    status TEXT,
    delivery_days INTEGER
)
""")

shipments = [
    ("S101", "Hyderabad", "Chennai", "Delivered", 2),
    ("S102", "Mumbai", "Delhi", "Delayed", 5),
    ("S103", "Hyderabad", "Bangalore", "Delivered", 1),
    ("S104", "Chennai", "Mumbai", "Delayed", 4),
    ("S105", "Delhi", "Hyderabad", "Delivered", 3),
    ("S106", "Bangalore", "Pune", "Delivered", 2),
    ("S107", "Mumbai", "Chennai", "Delayed", 6),
    ("S108", "Delhi", "Mumbai", "Delivered", 2),
    ("S109", "Pune", "Hyderabad", "Delayed", 5),
    ("S110", "Chennai", "Bangalore", "Delivered", 3)
]

cursor.executemany("""
INSERT OR REPLACE INTO shipments
VALUES (?, ?, ?, ?, ?)
""", shipments)

conn.commit()
conn.close()

print("Shipment database created successfully!")
