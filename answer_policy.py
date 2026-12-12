
import os
import chromadb

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

db = chromadb.PersistentClient(path="policy_db")
collection = db.get_collection(name="insurance_policy")

# 10 test questions
questions = [
    "What is the maximum medical coverage?",
    "How many hours of hospitalization are required?",
    "What is the initial waiting period?",
    "What is the waiting period for pre-existing diseases?",
    "How many days of pre-hospitalization expenses are covered?",
    "Who is the Prime Minister of India?",
    "What is the weather today?",
    "How do I cook biryani?",
    "Who won the football World Cup?",
    "What is the capital of Japan?"
]

for question in questions:

    print("\nQUESTION:", question)

    # Search policy
    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=question,
        config={"task_type": "RETRIEVAL_QUERY"}
    )

    results = collection.query(
        query_embeddings=[response.embeddings[0].values],
        n_results=3
    )

    policy_text = "\n".join(results["documents"][0])

    # Generate answer
    prompt = f"""
    Answer using ONLY the policy information below.
    If the answer is not available, say:
    Information not available in the policy.

    Policy information:
    {policy_text}

    Question:
    {question}
    """

    answer = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    print("ANSWER:", answer.text)
