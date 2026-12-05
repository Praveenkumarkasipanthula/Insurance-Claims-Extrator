# Test Cases — Insurance Claims Extractor

## 1. Purpose

Test whether the AI system extracts accurate information from insurance documents.

## 2. Basic Test Cases

| Test | Scenario | Expected Result |
|---|---|---|
| TC01 | All five fields are present | Extract all five fields |
| TC02 | Claim ID is missing | Return null |
| TC03 | Policy number is missing | Return null |
| TC04 | Claim amount is missing | Return null |
| TC05 | Document contains incorrect formatting | Handle without crashing |
| TC06 | Document contains conflicting values | Flag for review |
| TC07 | Document is unreadable | Report extraction failure |
| TC08 | AI invents information | Identify hallucination |
| TC09 | Invalid JSON response | Reject or flag output |
| TC10 | Valid document | Produce structured JSON |

## 3. Testing Dataset

- Start with 3 sample documents.
- Expand to 10 documents.
- Use synthetic documents initially.
- Maintain expected answers for comparison.

## 4. Evaluation

Compare extracted values against verified document values.

Record:
- Correctly extracted fields.
- Missing fields.
- Incorrect fields.
- Invented fields.

## 5. Success Criteria

- All 10 documents are tested.
- Extraction results are compared with expected values.
- Missing information is represented as null.
- Invented information is identified.
- Invalid outputs are flagged.

## 6. Final Deliverable

A claims extractor tested on ten documents, with documented test results.