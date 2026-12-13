
import sqlite3
import matplotlib.pyplot as plt

conn = sqlite3.connect("file:shipments.db?mode=ro", uri=True)
cursor = conn.cursor()

cursor.execute("""
SELECT status, COUNT(*)
FROM shipments
GROUP BY status
""")

results = cursor.fetchall()
conn.close()

labels = [row[0] for row in results]
values = [row[1] for row in results]

plt.bar(labels, values)

plt.title("Weekly Shipment Status")
plt.xlabel("Shipment Status")
plt.ylabel("Number of Shipments")

for i, value in enumerate(values):
    plt.text(i, value, str(value), ha="center")

plt.tight_layout()
plt.savefig("shipment_chart.png")
plt.show()

print("Chart saved as shipment_chart.png")
