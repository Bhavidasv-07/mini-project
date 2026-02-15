from pathlib import Path


def generate_docx(output_path: Path, text: str, data: dict) -> Path:
    from docx import Document

    document = Document()
    document.add_heading("Digitized Document", 0)
    document.add_paragraph(text)
    for key, value in data.items():
        document.add_paragraph(f"{key}: {value}")
    document.save(output_path)
    return output_path


def generate_pdf(output_path: Path, text: str, data: dict) -> Path:
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfgen import canvas

    pdf = canvas.Canvas(str(output_path), pagesize=A4)
    cursor = 800
    pdf.drawString(40, cursor, "Digitized Document")
    cursor -= 30
    pdf.drawString(40, cursor, text[:120])
    cursor -= 20
    for key, value in data.items():
        pdf.drawString(40, cursor, f"{key}: {value}")
        cursor -= 20
    pdf.save()
    return output_path


def generate_xlsx(output_path: Path, data: dict) -> Path:
    from openpyxl import Workbook

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Extracted Data"
    sheet.append(["Field", "Value"])
    for key, value in data.items():
        sheet.append([key, value])
    workbook.save(output_path)
    return output_path
