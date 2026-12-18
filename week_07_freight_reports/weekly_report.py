
import sqlite3
from datetime import date
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "shipments.db"
REPORT_PATH = BASE_DIR / "weekly_freight_report.txt"


def generate_weekly_report():

    conn = sqlite3.connect(
        f"file:{DB_PATH}?mode=ro",
        uri=True
    )
    cursor = conn.cursor()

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
    average_days = cursor.fetchone()[0] or 0

    cursor.execute("""
    SELECT shipment_id, origin, destination, delivery_days
    FROM shipments
    WHERE status COLLATE NOCASE = 'Delayed'
    """)
    delayed_shipments = cursor.fetchall()

    conn.close()

    delivery_rate = delivered / total * 100 if total else 0
    delay_rate = delayed / total * 100 if total else 0

    if delay_rate > 30:
        anomaly = "Warning: Delay rate is unusually high."
    else:
        anomaly = "No unusually high delay rate detected."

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

    REPORT_PATH.write_text(report)

    return report


if __name__ == "__main__":
    print(generate_weekly_report())
    print("\nReport saved as weekly_freight_report.txt")
