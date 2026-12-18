# AI Operations Copilot

An AI-powered business operations assistant built using Python, FastAPI, Gemini, ChromaDB, SQLite and Docker.

## Project Overview

AI Operations Copilot combines four business workflows into one web application.

## Features

### 1. Claims Management
- Extract information from insurance claim documents.
- Support PDF and image documents.
- Validate extracted data using Pydantic.
- Evaluate extraction accuracy.

### 2. Policy Intelligence
- Search insurance policy documents.
- Generate answers using retrieved policy information.
- Provide grounded answers from policy content.

### 3. Returns & Refunds
- Classify customer return emails.
- Check order and return eligibility.
- Apply safety guardrails.
- Flag high-value refunds for human review.

### 4. Freight Analytics
- Query shipment information using natural language.
- Generate weekly freight reports.
- Display shipment performance charts.
- Evaluate text-to-SQL results.

## Technology Stack

- Python
- FastAPI
- Google Gemini API
- ChromaDB
- SQLite
- Pydantic
- Matplotlib
- Docker

## Project Structure

```text
Insurance-Claims-Extrator/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── README.md
├── policy_db/
│
├── week_01_claim_extraction/
├── week_02_evaluation/
├── week_03_policy_search/
├── week_05_ai_agent/
├── week_06_safety/
├── week_07_freight_reports/
│
├── shipments.db
└── sample_documents/
```

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add:

```text
GEMINI_API_KEY=your_api_key
```

Start the application:

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

## Run Using Docker

Build the Docker image:

```bash
docker build -t insurance-claims-copilot .
```

Run the container:

```bash
docker run -d \
  --name insurance-copilot \
  -p 8000:8000 \
  --env-file .env \
  insurance-claims-copilot
```

## Learning Roadmap

This project was developed across an eight-week AI engineering learning roadmap:

1. Claims extraction
2. Extraction evaluation
3. Policy document search
4. Grounded policy question answering
5. AI agent development
6. Safety guardrails
7. Freight analytics and reporting
8. Docker deployment and handover

## Future Improvements

- Production-grade authentication and authorization.
- Persistent human approval workflow.
- Stronger SQL security.
- Cloud deployment and monitoring.

## Disclaimer

This is an educational MVP. It is not a production-ready insurance claims or financial decision-making system.