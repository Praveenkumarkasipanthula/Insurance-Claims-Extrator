
import os
import chromadb

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Connect to existing database
db = chromadb.PersistentClient(path="policy_db")
collection = db.get_collection(name="insurance_policy")

# 10 test questions and expected keywords
tests = [
    ("What is the hospitalization coverage limit?", "500,000"),
    ("How many hours of hospitalization are required?", "24"),
    ("What is the initial waiting period?", "30 days"),
    ("What is the waiting period for pre-existing diseases?", "24-month"),
    ("Are accidents covered during the initial waiting period?", "accidents"),
    ("How many days of pre-hospitalization expenses are covered?", "30 days"),
    ("How many days of post-hospitalization expenses are covered?", "60 days"),
    ("Is cosmetic treatment covered?", "cosmetic treatment"),
    ("What documents are needed to submit a claim?", "discharge summary"),
    ("Does submitting documents guarantee claim approval?", "does not guarantee")
]

correct = 0

# Test all questions
for question, keyword in tests:

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=question,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_QUERY"
        )
    )

    results = collection.query(
        query_embeddings=[response.embeddings[0].values],
        n_results=5
    )

    chunks = results["documents"][0]

    found = any(keyword.lower() in chunk.lower() for chunk in chunks)

    if found:
        correct += 1

    print("\nQuestion:", question)
    print("Relevant information found:", found)

# Final Recall@5
print("\nRecall@5:", correct, "/ 10")
print("Recall@5 percentage:", correct * 10, "%")
