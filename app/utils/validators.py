from fastapi import HTTPException, UploadFile

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".pdf"}


def validate_upload(file: UploadFile, max_size_mb: int, size_bytes: int) -> None:
    extension = f".{file.filename.split('.')[-1].lower()}" if file.filename else ""
    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="Unsupported file type")

    if size_bytes > max_size_mb * 1024 * 1024:
        raise HTTPException(status_code=400, detail=f"File exceeds {max_size_mb} MB")
