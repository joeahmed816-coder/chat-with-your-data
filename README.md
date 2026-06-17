Chat with Your Data 📚🤖

A Retrieval-Augmented Generation (RAG) application that allows users to upload their own documents and chat with them using Large Language Models (LLMs).

The system supports multiple file types, extracts their content, generates embeddings, stores them in a vector database, retrieves relevant information, and generates context-aware answers with source attribution.

---

Features

- Upload multiple files simultaneously
- Supports:
  - PDF (.pdf)
  - Word (.docx)
  - Excel (.xlsx)
  - PowerPoint (.pptx)
- OCR support for scanned PDFs
- Metadata storage for uploaded files
- Semantic search using FAISS
- Streaming responses (ChatGPT-like experience)
- Source citation in answers
- Retrieval-Augmented Generation (RAG) pipeline

---

Tech Stack

Backend

- FastAPI
- Python 3.12+

LLM

- OpenAI GPT-4o-mini

Embeddings

- OpenAI text-embedding-3-small

Vector Database

- FAISS

File Processing

- PyPDF
- python-docx
- openpyxl
- python-pptx
- pdf2image
- pytesseract
- Pillow

---

Project Structure

backend/
│
├── main.py
│
├── routers/
│   ├── upload.py
│   └── chat.py
│
├── services/
│   ├── file_processor.py
│   ├── vector_store.py
│   └── llm_service.py
│
├── data/
│   ├── faiss_index/
│   └── metadata.json
│
└── requirements.txt

---

Architecture

Upload Files
      ↓
Text Extraction
      ↓
OCR (if needed)
      ↓
Chunking
      ↓
Embeddings
      ↓
FAISS Vector Store
      ↓
Similarity Search
      ↓
Context Retrieval
      ↓
GPT-4o-mini
      ↓
Streaming Response

---

API Endpoints

Upload Documents

POST "/upload"

Upload one or more files and build/update the vector database.

---

Chat

POST "/chat"

Ask questions about your uploaded documents.

Example:

{
  "question": "What is Machine Learning?"
}

---

Installation

Clone Repository

git clone <repo-url>
cd chat-with-your-data

Create Virtual Environment

python -m venv .venv

Activate Environment

Windows:

.venv\Scripts\activate

Linux/macOS:

source .venv/bin/activate

Install Dependencies

pip install -r requirements.txt

Create .env

OPENAI_API_KEY=your_api_key_here

Run Server

uvicorn backend.main:app --reload

---

Future Improvements

- Hybrid Search (BM25 + Vector Search)
- ChromaDB/Pinecone support
- Background processing with Celery
- Multi-user authentication
- Conversation memory
- Redis caching
- Reranking models
- Docker support
- Kubernetes deployment

---

Learning Objectives

This project demonstrates:

- FastAPI development
- Document processing pipelines
- Retrieval-Augmented Generation (RAG)
- Vector databases (FAISS)
- OpenAI APIs
- Embeddings
- Streaming responses
- Software architecture and project organization
- Production-ready AI application design