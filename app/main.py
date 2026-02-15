from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.database import Base, engine
from app.routes.download import router as download_router
from app.routes.process import router as process_router
from app.routes.upload import router as upload_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Automated Handwritten Document Digitization API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload_router)
app.include_router(process_router)
app.include_router(download_router)

app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
