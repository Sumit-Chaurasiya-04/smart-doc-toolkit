import os
from fpdf import FPDF

DATA_DIR = os.path.join("data", "sample")
os.makedirs(DATA_DIR, exist_ok=True)

def create_dummy_pdf(filename, content):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"File: {filename}", ln=1, align="C")
    pdf.multi_cell(0, 10, txt=content)
    pdf.output(os.path.join(DATA_DIR, filename))
    print(f"Created {filename}")

samples = [
    ("invoice_august.pdf", "This is an invoice for August 2025. Total amount: $500 for services rendered."),
    ("project_specs.pdf", "Project Specifications: Build a Python toolkit using Streamlit and AI."),
    ("meeting_notes.pdf", "Meeting Notes: discussed the roadmap for the next 10 years. AI is key.")
]

if __name__ == "__main__":
    print("Generating sample data...")
    for name, text in samples:
        create_dummy_pdf(name, text)
    print("Done! Check data/sample/")