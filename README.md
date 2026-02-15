# Automated Handwritten Document Digitization System

## Overview
This project converts handwritten or scanned academic documents into structured digital formats (PDF, DOCX, XLSX).

## Features
- Image upload (JPG, PNG, PDF)
- Preprocessing using OpenCV
- Layout detection module placeholder for YOLOv8
- OCR module placeholder for PaddleOCR
- Information extraction for academic fields
- Output generation (PDF, Word, Excel)
- SQLite database storage
- Minimal web UI for upload/process/download flow

## Tech Stack
- Python 3.10+
- FastAPI
- OpenCV
- SQLAlchemy + SQLite
- python-docx
- ReportLab
- openpyxl
- HTML/CSS/JS

## Installation
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000.

## API Endpoints
- `POST /upload`
- `POST /process`
- `GET /download/{job_id}/{format_name}`

## Folder Structure
```text
app/
  routes/
  services/
  utils/
frontend/
uploads/
outputs/
models/
```

## Future Improvements
- Add production PaddleOCR and YOLOv8 pipelines
- Add model serving for NER
- Add Docker deployment
- Add authentication and job queue
