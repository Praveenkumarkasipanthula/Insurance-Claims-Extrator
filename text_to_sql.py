
import os
import sqlite3
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

question = input("Ask a shipment question: ")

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

sql = response.text.strip().replace("```sql", "").replace("```", "").strip()

print("\nGenerated SQL:")
print(sql)

if not sql.lower().startswith("select ") and not sql.lower().startswith("select\n"):
    print("\nOnly SELECT queries are allowed.")
    raise SystemExit

if ";" in sql:
    print("\nMultiple SQL statements are not allowed.")
    raise SystemExit

try:
    conn = sqlite3.connect("file:shipments.db?mode=ro", uri=True)
    conn.execute("PRAGMA query_only = ON")

    cursor = conn.cursor()
    cursor.execute(sql)

    print("\nDatabase Result:")
    print(cursor.fetchall())

    conn.close()

except Exception as e:
    print("\nSQL execution error:", e)
