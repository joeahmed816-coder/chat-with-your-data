from langchain_classic.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_classic.schema import Document
import os
import json
from datetime import datetime

INDEX_PATH = "backend/data/faiss_index"
METADATA_PATH = "backend/data/metadata.json"


def load_metadata():
    if os.path.exists(METADATA_PATH):
        with open(METADATA_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_metadata(metadata):
    os.makedirs(os.path.dirname(METADATA_PATH), exist_ok=True)
    with open(METADATA_PATH, "w", encoding="utf-8") as f:
        json.dump(metadata, f, ensure_ascii=False, indent=2)


def build_vector_store(texts_with_metadata):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    all_docs = []

    for item in texts_with_metadata:
        chunks = splitter.create_documents(
            [item["text"]],
            metadatas=[{
                "filename": item["filename"],
                "upload_time": item["upload_time"]
            }]
        )
        all_docs.extend(chunks)

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )

    # لو في index قديم → merge معاه
    if os.path.exists(INDEX_PATH):
        existing = FAISS.load_local(
            INDEX_PATH,
            embeddings,
            allow_dangerous_deserialization=True
        )
        existing.add_documents(all_docs)
        existing.save_local(INDEX_PATH)
    else:
        vector_store = FAISS.from_documents(all_docs, embeddings)
        vector_store.save_local(INDEX_PATH)


def load_vector_store():
    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )
    return FAISS.load_local(
        INDEX_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )