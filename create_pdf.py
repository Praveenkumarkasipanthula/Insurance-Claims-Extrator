
import fitz

# Create a new PDF
pdf = fitz.open()

# Add a page
page = pdf.new_page()

# Add insurance claim content
content = """
INSURANCE CLAIM FORM

Claim ID: CLM-004
Customer Name: Kiran Reddy
Policy Number: POL-1004
Incident Date: 2026-12-01
Claim Amount: INR 92,000

Incident Description:
The customer's vehicle was damaged in a road accident.
"""

# Insert text into the page
page.insert_text(
    (72, 72),
    content,
    fontsize=12
)

# Save PDF inside sample_documents
pdf.save("sample_documents/claim_004.pdf")

# Close PDF
pdf.close()

print("PDF created successfully!")
