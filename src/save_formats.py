import csv, os
from docx import Document
from fpdf import FPDF

# Convert CSV to TXT
def csv_to_txt(csv_path, txt_path):
    with open(csv_path, encoding='utf-8') as f, open(txt_path, 'w', encoding='utf-8') as out:
        next(f)  # skip header
        for line in f:
            out.write(line.split(',',1)[1].strip() + "\n")

# Convert CSV to DOCX
def csv_to_docx(csv_path, docx_path):
    doc = Document()
    with open(csv_path, encoding='utf-8') as f:
        next(f)
        for i, line in enumerate(f):
            text = line.split(',',1)[1].strip()
            doc.add_paragraph(text)
    doc.save(docx_path)

# Convert CSV to PDF
def csv_to_pdf(csv_path, pdf_path):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    with open(csv_path, encoding='utf-8') as f:
        next(f)
        for line in f:
            text = line.split(',',1)[1].strip()
            for chunk in [text[i:i+120] for i in range(0,len(text),120)]:
                pdf.cell(0, 8, chunk, ln=True)
    pdf.output(pdf_path)

# Main
if __name__ == "__main__":
    csv_path = "data/raw/generated.csv"
    os.makedirs("data/raw/exports", exist_ok=True)
    csv_to_txt(csv_path, "data/raw/exports/generated.txt")
    csv_to_docx(csv_path, "data/raw/exports/generated.docx")
    #csv_to_pdf(csv_path, "data/raw/exports/generated.pdf")
    print("Saved CSV, TXT, DOCX, PDF")