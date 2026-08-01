from fastapi import APIRouter, UploadFile, File
import os

from app.services.pdf_loader import load_pdf
from app.services.text_splitter import split_text
from app.vectorstore.faiss_db import create_vector_store

router = APIRouter(prefix="/resume", tags=["Resume"])

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/upload")
async def upload_resume(file: UploadFile = File(...)):

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as f:
        f.write(await file.read())

    text = load_pdf(file_path)

    chunks = split_text(text)

    create_vector_store(chunks)

    return {
        "message": "Resume uploaded successfully!",
        "chunks": len(chunks)
    }