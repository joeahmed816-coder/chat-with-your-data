from fastapi import APIRouter, UploadFile, File
from typing import List
from datetime import datetime

from backend.services.file_processor import extract_text
from backend.services.vector_store import (
    build_vector_store,
    load_metadata,
    save_metadata
)

router = APIRouter()


@router.post("/upload")
async def upload_documents(
    files: List[UploadFile] = File(...)
):
    metadata = load_metadata()
    texts_with_metadata = []

    for file in files:
        content = await file.read()
        text = extract_text(content, file.filename)

        upload_time = datetime.now().isoformat()

        texts_with_metadata.append({
            "text": text,
            "filename": file.filename,
            "upload_time": upload_time
        })

        metadata.append({
            "filename": file.filename,
            "size_bytes": len(content),
            "upload_time": upload_time
        })

    build_vector_store(texts_with_metadata)
    save_metadata(metadata)

    return {
        "message": f"Uploaded {len(files)} file(s) successfully",
        "files": [f.filename for f in files]
    }