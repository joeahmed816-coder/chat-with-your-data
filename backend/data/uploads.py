from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File

from backend.services.file_processor import (
    extract_text
)

from backend.services.vector_store import (
    build_vector_store
)

router = APIRouter()


@router.post("/upload")

async def upload_document(
    file: UploadFile = File(...)
):

    content = await file.read()

    text = extract_text(
        content,
        file.filename
    )

    build_vector_store(text)

    return {
        "message": "Uploaded Successfully"
    }