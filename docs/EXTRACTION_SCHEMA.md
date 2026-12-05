# Extraction Schema — Insurance Claims Extractor

## 1. Purpose

Define the five fields our AI system must extract from insurance claim documents.

## 2. Required Fields

| Field | Data Type | Missing Value |
|---|---|---|
| claim_id | String | null |
| customer_name | String | null |
| policy_number | String | null |
| incident_date | String | null |
| claim_amount | Number | null |

## 3. Example Output

```json
{
  "claim_id": "CLM-1001",
  "customer_name": "John Smith",
  "policy_number": "POL-12345",
  "incident_date": "2026-11-20",
  "claim_amount": 5000.00
}
```

## 4. Missing Information Example

If the document does not contain a policy number:

```json
{
  "claim_id": "CLM-1001",
  "customer_name": "John Smith",
  "policy_number": null,
  "incident_date": "2026-11-20",
  "claim_amount": 5000.00
}
```

## 5. Important Rules

- Use only information present in the document.
- Never invent missing values.
- Use null for unavailable information.
- Preserve the original meaning of extracted values.
- Validate all five fields before accepting the output.