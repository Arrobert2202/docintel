import uuid
from pathlib import Path

from fastapi import FastAPI, HTTPException, UploadFile, File

from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends

from app.db import get_session
from app.models import Document

app = FastAPI(title="docintel")

UPLOAD_DIR = Path("uploads")
MAX_SIZE = 10 * 1024 * 1024  # 10 MB
ALLOWED_TYPES = {
    "application/pdf": ".pdf",
    "image/png": ".png",
    "image/jpeg": ".jpg",
}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/documents")
async def upload_document(
    file: UploadFile = File(...),
    session: AsyncSession = Depends(get_session)
):
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(status_code=415, detail="Unsupported file type")
   
    content = await file.read()
    if len(content) > MAX_SIZE:
        raise HTTPException(status_code=413, detail="File too large")

    UPLOAD_DIR.mkdir(exist_ok=True)
    document_id = uuid.uuid4().hex
    path = UPLOAD_DIR / f"{document_id}{ALLOWED_TYPES[file.content_type]}"
    path.write_bytes(content)

    document = Document(
        id=document_id,
        original_filename=file.filename,
        content_type=file.content_type,
        size=len(content),
    )
    session.add(document)
    await session.commit()

    return {"id": document_id, "filename": file.filename, "size": len(content), "status": document.status}