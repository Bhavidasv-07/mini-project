from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import DocumentJob

router = APIRouter(prefix="/download", tags=["download"])


@router.get("/{job_id}/{format_name}")
def download_file(job_id: int, format_name: str, db: Session = Depends(get_db)):
    job = db.get(DocumentJob, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    path_map = {
        "docx": job.output_docx_path,
        "pdf": job.output_pdf_path,
        "xlsx": job.output_xlsx_path,
    }
    file_path = path_map.get(format_name)
    if not file_path:
        raise HTTPException(status_code=404, detail="Output format not ready")

    output = Path(file_path)
    if not output.exists():
        raise HTTPException(status_code=404, detail="File not found")

    return FileResponse(path=output, filename=output.name)
