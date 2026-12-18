
import sqlite3

conn = sqlite3.connect("file:shipments.db?mode=ro", uri=True)
cursor = conn.cursor()

queries = {
    "Delivered": """
        SELECT COUNT(*) FROM shipments
        WHERE status COLLATE NOCASE = 'Delivered'
    """,
    "Delayed": """
        SELECT COUNT(*) FROM shipments
        WHERE status COLLATE NOCASE = 'Delayed'
    """
}

print("CHART DATA TRACEABILITY")
print("-----------------------")

for label, sql in queries.items():
    cursor.execute(sql)
    value = cursor.fetchone()[0]

    print(f"\nChart label: {label}")
    print(f"Chart value: {value}")
    print("Source SQL:")
    print(sql.strip())

conn.close()
