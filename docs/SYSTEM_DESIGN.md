# System Design — Insurance Claims Extractor

## 1. System Overview

The system reads insurance claim documents and extracts five important fields using an LLM API.

## 2. System Workflow

1. User provides a PDF or image.
2. System reads the document.
3. System extracts text.
4. Extracted text is sent to the LLM API.
5. The LLM returns five structured fields.
6. The system validates the response.
7. Validated results are saved as JSON.

## 3. Input

- PDF documents
- Image documents

## 4. Processing

- Document text extraction
- AI-based information extraction
- JSON formatting
- Data validation

## 5. Output

A structured JSON record containing:

- Claim ID
- Customer Name
- Policy Number
- Incident Date
- Claim Amount

## 6. System Limitations

- One document at a time initially.
- No automatic claim decisions.
- No automatic payments.
- Human review remains necessary for uncertain information.

## 7. Design Principle

Keep the system simple, understandable and easy to test.