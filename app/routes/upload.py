from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db
from app.models import DocumentJob
from app.utils.file_handler import save_upload
from app.utils.validators import validate_upload

router = APIRouter(prefix="/upload", tags=["upload"])


@router.post("")
async def upload_document(file: UploadFile = File(...), db: Session = Depends(get_db)):
    payload = await file.read()
    validate_upload(file, settings.max_upload_size_mb, len(payload))

    saved_path = save_upload(file, settings.upload_path, payload)
    job = DocumentJob(original_filename=file.filename or "unknown", uploaded_path=str(saved_path))
    db.add(job)
    db.commit()
    db.refresh(job)

    return {"job_id": job.id, "filename": file.filename, "path": str(saved_path)}
