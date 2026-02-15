from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db
from app.models import DocumentJob
from app.services.information_extraction import extract_entities
from app.services.layout_detection import detect_layout
from app.services.ocr_engine import extract_text
from app.services.output_generator import generate_docx, generate_pdf, generate_xlsx
from app.services.preprocessing import preprocess_image

router = APIRouter(prefix="/process", tags=["process"])


class ProcessRequest(BaseModel):
    job_id: int


@router.post("")
def process_document(payload: ProcessRequest, db: Session = Depends(get_db)):
    job = db.get(DocumentJob, payload.job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    uploaded_path = Path(job.uploaded_path)
    preprocessed = preprocess_image(uploaded_path)
    layout = detect_layout(preprocessed)
    extracted_text = extract_text(preprocessed)
    structured = extract_entities(extracted_text)

    docx_path = settings.output_path / f"{job.id}.docx"
    pdf_path = settings.output_path / f"{job.id}.pdf"
    xlsx_path = settings.output_path / f"{job.id}.xlsx"

    generate_docx(docx_path, extracted_text, structured)
    generate_pdf(pdf_path, extracted_text, structured)
    generate_xlsx(xlsx_path, structured)

    job.extracted_text = extracted_text
    job.structured_data = {"entities": structured, "layout": layout}
    job.output_docx_path = str(docx_path)
    job.output_pdf_path = str(pdf_path)
    job.output_xlsx_path = str(xlsx_path)
    db.commit()

    return {
        "job_id": job.id,
        "text_preview": extracted_text[:200],
        "structured_data": structured,
        "downloads": {
            "docx": f"/download/{job.id}/docx",
            "pdf": f"/download/{job.id}/pdf",
            "xlsx": f"/download/{job.id}/xlsx",
        },
    }
