
# Product Rules — Insurance Claims Extractor

## 1. Project Objective

Build a simple AI system that extracts structured information from insurance claim documents and invoices.

The goal is to reduce manual data entry for insurance employees.

## 2. Input Rules

- Accept PDF documents and images.
- Process one document at a time initially.
- Extract text from the provided document.
- Handle unreadable documents appropriately.

## 3. Extraction Rules

Extract these five fields:

1. Claim ID
2. Customer Name
3. Policy Number
4. Incident Date
5. Claim Amount

## 4. AI Rules

- Use an LLM API for information extraction.
- Do not invent missing information.
- Do not guess values.
- Return null when information is unavailable.
- Extract information only from the supplied document.

## 5. Validation Rules

- Validate the extracted JSON.
- Check field names and data types.
- Identify missing values.
- Identify invalid values.

## 6. Testing Rules

- Initially experiment with three documents.
- Test context, temperature and few-shot prompting.
- Check token usage.
- Check for hallucinated information.
- Final system must be tested on ten documents.

## 7. Output Rules

- Return structured JSON.
- Keep the output consistent.
- Make missing information visible.

## 8. Project Limitations

- No automatic claim approval.
- No automatic payments.
- No complex AI agents.
- No unnecessary architecture.

**Core Principle:** Extract accurately. Never invent information. Validate every result.