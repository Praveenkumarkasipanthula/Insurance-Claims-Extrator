
import os
import pymupdf
import chromadb

from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Read insurance policy PDF
pdf_path = "policy_documents/sample_insurance_policy.pdf"

document = pymupdf.open(pdf_path)

policy_text = ""

for page in document:
    policy_text += page.get_text()

# Split text into chunks
chunk_size = 500
chunks = []

for i in range(0, len(policy_text), chunk_size):
    chunks.append(policy_text[i:i + chunk_size])

print("Total chunks:", len(chunks))

# Generate embeddings
response = client.models.embed_content(
    model="gemini-embedding-001",
    contents=chunks,
    config=types.EmbedContentConfig(
        task_type="RETRIEVAL_DOCUMENT"
    )
)

embeddings = [item.values for item in response.embeddings]

# Store embeddings in ChromaDB
db = chromadb.PersistentClient(path="policy_db")

collection = db.get_or_create_collection(
    name="insurance_policy"
)

collection.upsert(
    ids=[f"chunk_{i}" for i in range(len(chunks))],
    documents=chunks,
    embeddings=embeddings
)

print("Embeddings created successfully!")
print("Chunks stored:", collection.count())
