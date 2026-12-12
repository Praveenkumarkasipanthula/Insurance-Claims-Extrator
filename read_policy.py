import pymupdf

# Open insurance policy PDF
pdf_path = "policy_documents/sample_insurance_policy.pdf"

document = pymupdf.open(pdf_path)

# Read all pages
policy_text = ""

for page in document:
    policy_text += page.get_text()

# Split text into chunks
chunk_size = 500

chunks = []

for i in range(0, len(policy_text), chunk_size):
    chunk = policy_text[i:i + chunk_size]
    chunks.append(chunk)

# Display chunks
print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\nCHUNK {i + 1}:")
    print(chunk)