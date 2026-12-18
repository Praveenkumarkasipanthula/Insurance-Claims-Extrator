
import os
import tempfile
from pathlib import Path

import chromadb
from dotenv import load_dotenv
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel
from google import genai

from week_01_claim_extraction.claim_service import extract_claim
from week_02_evaluation.evaluate import evaluate_claim
from week_05_ai_agent.agent import process_return_email
from week_07_freight_reports.text_to_sql import query_shipments
from week_07_freight_reports.weekly_report import generate_weekly_report
from week_07_freight_reports.shipment_chart import generate_shipment_chart


# 1. Project paths
BASE_DIR = Path(__file__).resolve().parent
CHART_PATH = BASE_DIR / "shipment_chart.png"


# 2. Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=api_key)


# 3. Connect to ChromaDB
chroma_client = chromadb.PersistentClient(
    path=str(BASE_DIR / "policy_db")
)

collection = chroma_client.get_collection(
    name="insurance_policy"
)


# 4. Create FastAPI application
app = FastAPI(
    title="AI Operations Copilot",
    description="AI-powered business operations assistant",
    version="1.0"
)


# 5. Request models
class Question(BaseModel):
    question: str


class ReturnRequest(BaseModel):
    email: str


class ShipmentQuestion(BaseModel):
    question: str


# 6. Homepage
@app.get("/", response_class=HTMLResponse)
async def home():

    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>AI Operations Copilot</title>

        <style>
            body {
                font-family: Arial, sans-serif;
                background: #f4f6fb;
                margin: 0;
                padding: 30px;
                color: #222;
            }

            h1 {
                text-align: center;
                color: #172554;
            }

            .subtitle {
                text-align: center;
                color: #64748b;
                margin-bottom: 35px;
            }

            .container {
                max-width: 1100px;
                margin: auto;
                display: grid;
                grid-template-columns: repeat(2, 1fr);
                gap: 20px;
            }

            .card {
                background: white;
                padding: 25px;
                border-radius: 12px;
                box-shadow: 0 3px 12px #00000010;
            }

            h2 {
                color: #1e40af;
            }

            input, textarea, button {
                width: 100%;
                box-sizing: border-box;
                padding: 12px;
                margin-top: 12px;
                border-radius: 6px;
                font-size: 15px;
            }

            input, textarea {
                border: 1px solid #cbd5e1;
            }

            textarea {
                min-height: 120px;
                resize: vertical;
            }

            button {
                background: #2563eb;
                color: white;
                border: none;
                cursor: pointer;
            }

            button:hover {
                background: #1d4ed8;
            }

            pre {
                background: #f1f5f9;
                padding: 12px;
                border-radius: 6px;
                white-space: pre-wrap;
                overflow-wrap: anywhere;
            }

            .chart {
                width: 100%;
                margin-top: 15px;
                border-radius: 8px;
            }

            @media(max-width: 700px) {
                .container {
                    grid-template-columns: 1fr;
                }
            }
        </style>
    </head>

    <body>

        <h1>AI Operations Copilot</h1>

        <p class="subtitle">
            Intelligent automation for business operations
        </p>

        <div class="container">

            <!-- Claims Management -->
            <div class="card">
                <h2>Claims Management</h2>

                <p>
                    Upload a claim document to extract and evaluate
                    claim information.
                </p>

                <input
                    type="file"
                    id="claimFile"
                    accept=".pdf,.txt,.png,.jpg,.jpeg"
                >

                <button onclick="extractClaim()">
                    Extract Claim
                </button>

                <pre id="claimResult">Results will appear here.</pre>
            </div>


            <!-- Policy Intelligence -->
            <div class="card">
                <h2>Policy Intelligence</h2>

                <p>
                    Ask questions about your insurance policy.
                </p>

                <input
                    type="text"
                    id="policyQuestion"
                    placeholder="Ask a policy question..."
                >

                <button onclick="askPolicy()">
                    Ask Question
                </button>

                <pre id="policyResult">Answers will appear here.</pre>
            </div>


            <!-- Returns and Refunds -->
            <div class="card">
                <h2>Returns & Refunds</h2>

                <p>
                    Enter a customer email to check return eligibility.
                </p>

                <textarea
                    id="returnEmail"
                    placeholder="I want to return my shoes. Order ID: ORD101."
                ></textarea>

                <button onclick="processReturn()">
                    Process Return Request
                </button>

                <pre id="returnResult">Results will appear here.</pre>
            </div>


            <!-- Week 7: Freight Analytics -->
            <div class="card">
                <h2>Freight Analytics</h2>

                <p>
                    Ask questions about shipment deliveries and delays.
                </p>

                <textarea
                    id="shipmentQuestion"
                    placeholder="Show all delayed shipments..."
                ></textarea>

                <button onclick="askShipment()">
                    Ask Shipment Question
                </button>

                <pre id="shipmentResult">Results will appear here.</pre>

                <hr>

                <h2>Weekly Freight Report</h2>

                <button onclick="generateReport()">
                    Generate Weekly Report
                </button>

                <pre id="reportResult">Report will appear here.</pre>

                <h2>Shipment Status Chart</h2>

                <button onclick="showChart()">
                    Generate Shipment Chart
                </button>

                <img
                    id="shipmentChart"
                    class="chart"
                    style="display:none;"
                    alt="Weekly shipment status chart"
                >

            </div>

        </div>


        <script>

            // Week 1 + Week 2: Claim extraction
            async function extractClaim() {

                const file =
                    document.getElementById("claimFile").files[0];

                if (!file) {
                    alert("Please select a claim document.");
                    return;
                }

                const formData = new FormData();
                formData.append("file", file);

                const resultBox =
                    document.getElementById("claimResult");

                resultBox.textContent = "Processing claim...";

                try {

                    const response = await fetch("/claims/extract", {
                        method: "POST",
                        body: formData
                    });

                    const data = await response.json();

                    resultBox.textContent =
                        JSON.stringify(data, null, 2);

                } catch (error) {

                    resultBox.textContent =
                        "Error: " + error.message;

                }
            }


            // Week 4: Policy questions
            async function askPolicy() {

                const question =
                    document.getElementById("policyQuestion").value;

                if (!question.trim()) {
                    alert("Please enter a question.");
                    return;
                }

                const resultBox =
                    document.getElementById("policyResult");

                resultBox.textContent = "Searching policy...";

                try {

                    const response = await fetch("/ask", {
                        method: "POST",
                        headers: {
                            "Content-Type": "application/json"
                        },
                        body: JSON.stringify({
                            question: question
                        })
                    });

                    const data = await response.json();

                    resultBox.textContent =
                        JSON.stringify(data, null, 2);

                } catch (error) {

                    resultBox.textContent =
                        "Error: " + error.message;

                }
            }


            // Week 5 + Week 6: Returns and safety
            async function processReturn() {

                const email =
                    document.getElementById("returnEmail").value;

                if (!email.trim()) {
                    alert("Please enter a customer email.");
                    return;
                }

                const resultBox =
                    document.getElementById("returnResult");

                resultBox.textContent =
                    "AI Agent is processing the request...";

                try {

                    const response = await fetch("/returns/process", {
                        method: "POST",
                        headers: {
                            "Content-Type": "application/json"
                        },
                        body: JSON.stringify({
                            email: email
                        })
                    });

                    const data = await response.json();

                    resultBox.textContent =
                        JSON.stringify(data, null, 2);

                } catch (error) {

                    resultBox.textContent =
                        "Error: " + error.message;

                }
            }


            // Week 7: Freight Analytics
            async function askShipment() {

                const question =
                    document.getElementById("shipmentQuestion").value;

                if (!question.trim()) {
                    alert("Please enter a shipment question.");
                    return;
                }

                const resultBox =
                    document.getElementById("shipmentResult");

                resultBox.textContent = "Analyzing shipments...";

                try {

                    const response = await fetch("/shipments/query", {
                        method: "POST",
                        headers: {
                            "Content-Type": "application/json"
                        },
                        body: JSON.stringify({
                            question: question
                        })
                    });

                    const data = await response.json();

                    resultBox.textContent =
                        JSON.stringify(data, null, 2);

                } catch (error) {

                    resultBox.textContent =
                        "Error: " + error.message;

                }
            }


            // Week 7: Generate weekly report
            async function generateReport() {

                const resultBox =
                    document.getElementById("reportResult");

                resultBox.textContent = "Generating weekly report...";

                try {

                    const response = await fetch(
                        "/shipments/weekly-report"
                    );

                    const data = await response.json();

                    if (!response.ok) {
                        throw new Error(data.detail || "Report generation failed.");
                    }

                    resultBox.textContent = data.report;

                } catch (error) {

                    resultBox.textContent =
                        "Error: " + error.message;

                }
            }


            // Week 7: Generate shipment chart
            async function showChart() {

                const chart =
                    document.getElementById("shipmentChart");

                chart.style.display = "block";
                chart.src = "/shipments/chart?t=" + Date.now();

                chart.onerror = function() {
                    chart.style.display = "none";
                    alert("Unable to generate shipment chart.");
                };

            }

        </script>

    </body>
    </html>
    """


# 7. Week 4: Policy question answering
@app.post("/ask")
async def ask_policy(data: Question):

    try:

        question = data.question

        embedding_response = client.models.embed_content(
            model="gemini-embedding-001",
            contents=question
        )

        question_embedding = (
            embedding_response.embeddings[0].values
        )

        results = collection.query(
            query_embeddings=[question_embedding],
            n_results=3
        )

        documents = results.get("documents", [[]])[0]

        if not documents:
            return {
                "answer": "Information not available in the policy.",
                "source": []
            }

        context = "\n\n".join(documents)

        prompt = f"""
        Answer the question using only the policy information below.

        If the answer is not available in the policy,
        say: Information not available in the policy.

        Policy information:
        {context}

        Question:
        {question}

        Give a clear and simple answer.
        """

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return {
            "answer": response.text,
            "source": documents
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# 8. Week 1 + Week 2: Claim extraction and evaluation
@app.post("/claims/extract")
async def extract_claim_endpoint(file: UploadFile = File(...)):

    extension = os.path.splitext(file.filename or "")[1].lower()

    if extension not in [".pdf", ".txt", ".png", ".jpg", ".jpeg"]:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, TXT, PNG and JPG files are supported."
        )

    temp_path = None

    try:

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=extension
        ) as temp_file:

            temp_file.write(await file.read())
            temp_path = temp_file.name

        claim_data = extract_claim(temp_path)

        claim_id = os.path.splitext(file.filename or "")[0]

        evaluation = evaluate_claim(
            claim_id,
            claim_data
        )

        return {
            "message": "Claim extracted successfully",
            "claim": claim_data,
            "evaluation": evaluation
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    finally:

        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


# 9. Week 5 + Week 6: Returns, refunds and safety
@app.post("/returns/process")
async def process_return(request: ReturnRequest):

    try:

        result = process_return_email(request.email)

        return {
            "message": "Return request processed successfully",
            "result": result
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# 10. Week 7: Freight Analytics - Natural language SQL
@app.post("/shipments/query")
async def shipment_query(request: ShipmentQuestion):

    try:

        result = query_shipments(request.question)

        return {
            "message": "Shipment analysis completed successfully",
            "result": result
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# 11. Week 7: Generate weekly freight report
@app.get("/shipments/weekly-report")
async def weekly_report_endpoint():

    try:

        report = generate_weekly_report()

        return {
            "message": "Weekly freight report generated successfully",
            "report": report
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# 12. Week 7: Generate and display shipment chart
@app.get("/shipments/chart")
async def shipment_chart_endpoint():

    try:

        chart_path = generate_shipment_chart()

        return FileResponse(
            chart_path,
            media_type="image/png",
            filename="shipment_chart.png"
        )

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
