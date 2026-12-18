
import os
import sqlite3
from pathlib import Path
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

DB_PATH = Path(__file__).resolve().parent.parent / "shipments.db"


def query_shipments(question: str):

    prompt = f"""
You are a Text-to-SQL assistant.

Database table: shipments

Columns:
- shipment_id
- origin
- destination
- status
- delivery_days

Convert the user's question into one SQLite SELECT query.

Rules:
- Generate only SELECT queries.
- Never generate INSERT, UPDATE, DELETE or DROP.
- Use COLLATE NOCASE when comparing text values.
- Return only SQL without markdown.

Question: {question}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    sql = response.text.strip()
    sql = sql.replace("```sql", "").replace("```", "").strip()

    if not sql.lower().startswith("select"):
        raise ValueError("Only SELECT queries are allowed.")

    if ";" in sql:
        raise ValueError("Multiple SQL statements are not allowed.")

    conn = sqlite3.connect(
        f"file:{DB_PATH}?mode=ro",
        uri=True
    )

    try:
        conn.execute("PRAGMA query_only = ON")
        cursor = conn.cursor()
        cursor.execute(sql)
        results = cursor.fetchall()

        return {
            "question": question,
            "sql": sql,
            "results": results
        }

    finally:
        conn.close()
