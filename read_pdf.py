
import fitz

# Open the PDF
pdf = fitz.open("sample_documents/claim_004.pdf")

# Read text from every page
for page in pdf:
    text = page.get_text()
    print(text)

# Close PDF
pdf.close()

