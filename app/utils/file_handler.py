from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile


def save_upload(file: UploadFile, upload_dir: Path, payload: bytes) -> Path:
    suffix = Path(file.filename).suffix if file.filename else ""
    destination = upload_dir / f"{uuid4().hex}{suffix}"
    destination.write_bytes(payload)
    return destination
