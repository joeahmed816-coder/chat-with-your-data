from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import os

from backend.services.vector_store import load_vector_store
from backend.services.llm_service import answer_question_stream

router = APIRouter()

INDEX_PATH = "backend/data/faiss_index"


class ChatRequest(BaseModel):
    question: str


@router.post("/chat")
def chat(data: ChatRequest):

    if not os.path.exists(INDEX_PATH):
        return {"answer": "من فضلك ارفع ملف الأول"}

    db = load_vector_store()

    docs = db.similarity_search(data.question, k=4)

    context = "\n".join(doc.page_content for doc in docs)
    sources = [
        doc.metadata.get("filename", "unknown")
        for doc in docs
    ]

    def stream_response():
        for chunk in answer_question_stream(
            context,
            data.question,
            sources
        ):
            yield chunk

    return StreamingResponse(
        stream_response(),
        media_type="text/plain"
    )