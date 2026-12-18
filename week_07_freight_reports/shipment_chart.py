
import sqlite3
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "shipments.db"
CHART_PATH = BASE_DIR / "shipment_chart.png"


def generate_shipment_chart():

    conn = sqlite3.connect(
        f"file:{DB_PATH}?mode=ro",
        uri=True
    )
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

    plt.figure(figsize=(7, 4))
    plt.bar(labels, values)

    plt.title("Weekly Shipment Status")
    plt.xlabel("Shipment Status")
    plt.ylabel("Number of Shipments")

    for i, value in enumerate(values):
        plt.text(i, value, str(value), ha="center")

    plt.tight_layout()
    plt.savefig(CHART_PATH)
    plt.close()

    return str(CHART_PATH)


if __name__ == "__main__":
    generate_shipment_chart()
    print("Chart saved as shipment_chart.png")
