
import os
import chromadb

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from google import genai

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=api_key)

# Connect to policy database
db = chromadb.PersistentClient(path="policy_db")
collection = db.get_collection(name="insurance_policy")

app = FastAPI()


class Question(BaseModel):
    question: str


# Web page
@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
    <head>
        <title>Insurance Policy Assistant</title>
        <style>
            body {
                font-family: Arial;
                max-width: 700px;
                margin: 50px auto;
                padding: 20px;
            }
            input {
                width: 75%;
                padding: 12px;
            }
            button {
                padding: 12px;
                cursor: pointer;
            }
            pre {
                white-space: pre-wrap;
                background: #f2f2f2;
                padding: 15px;
            }
        </style>
    </head>
    <body>
        <h1>Insurance Policy Assistant</h1>
        <p>Ask a question about your insurance policy.</p>

        <input id="question" placeholder="Enter your question">
        <button onclick="askQuestion()">Ask</button>

        <h3>Answer</h3>
        <p id="answer"></p>

        <h3>Source passages</h3>
        <pre id="source"></pre>

        <script>
            async function askQuestion() {
                const question = document.getElementById("question").value;

                document.getElementById("answer").textContent = "Loading...";
                document.getElementById("source").textContent = "";

                try {
                    const response = await fetch("/ask", {
                        method: "POST",
                        headers: {"Content-Type": "application/json"},
                        body: JSON.stringify({question: question})
                    });

                    const data = await response.json();

                    if (!response.ok) {
                        throw new Error(data.detail || "Something went wrong");
                    }

                    document.getElementById("answer").textContent = data.answer;
                    document.getElementById("source").textContent = data.source;

                } catch (error) {
                    document.getElementById("answer").textContent = error.message;
                }
            }
        </script>
    </body>
    </html>
    """


# Ask a question
@app.post("/ask")
def ask_question(request: Question):

    question = request.question.strip()

    if not question:
        return {
            "answer": "Please enter a question.",
            "source": ""
        }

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

    # Generate answer using retrieved policy information
    prompt = f"""
    Answer using ONLY the policy information below.

    If the answer is not available, say:
    Information not available in the policy.

    Do not use outside knowledge.

    Policy information:
    {policy_text}

    Question:
    {question}

    Give a short and clear answer.
    """

    answer = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return {
        "answer": answer.text or "No answer generated.",
        "source": policy_text
    }
