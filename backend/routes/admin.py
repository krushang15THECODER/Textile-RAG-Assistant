from datetime import datetime, timezone
import hashlib
from typing import Any, Dict, List
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status

from backend.config import get_mongodb_docs_collection_name
from backend.database import get_db
from backend.models import DocumentItemResponse
from backend.security import require_admin

router = APIRouter(prefix="/api/admin", tags=["Admin Operations"])


def _get_docs_collection():
    db = get_db()
    return db[get_mongodb_docs_collection_name()]


def _sync_missing_sources_to_registry(docs_coll, vs) -> None:
    """Ensure any chunks already in MongoDB vector store have a corresponding metadata record."""
    try:
        indexed_sources = vs.get_indexed_sources()
    except Exception:
        return

    if not indexed_sources:
        return

    existing_filenames = {
        doc.get("filename")
        for doc in docs_coll.find({}, {"filename": 1})
        if doc.get("filename")
    }
    now = datetime.now(timezone.utc)
    for source in indexed_sources:
        if source not in existing_filenames:
            doc_id = f"doc_{hashlib.md5(source.encode()).hexdigest()[:10]}"
            chunk_cnt = vs.get_document_chunks_count(source=source)
            docs_coll.update_one(
                {"document_id": doc_id},
                {
                    "$setOnInsert": {
                        "document_id": doc_id,
                        "filename": source,
                        "file_size": 0,
                        "upload_date": now.strftime("%Y-%m-%d %H:%M"),
                        "chunk_count": chunk_cnt,
                        "page_count": "Indexed",
                        "status": f"Indexed ({chunk_cnt} chunks)",
                        "created_at": now,
                        "updated_at": now,
                    }
                },
                upsert=True,
            )


@router.get("/documents", response_model=List[DocumentItemResponse])
async def list_documents(admin_user: dict = Depends(require_admin)):
    """Retrieve all indexed technical documents and vector statistics (Admin only)."""
    from src.vector_store import get_vector_store

    docs_coll = _get_docs_collection()
    vs = get_vector_store()
    _sync_missing_sources_to_registry(docs_coll, vs)

    cursor = docs_coll.find({}).sort("created_at", -1)
    items: List[DocumentItemResponse] = []
    for doc in cursor:
        items.append(
            DocumentItemResponse(
                document_id=doc["document_id"],
                filename=doc.get("filename", "unknown"),
                file_size=doc.get("file_size", 0),
                upload_date=doc.get("upload_date", ""),
                chunk_count=doc.get("chunk_count", 0),
                page_count=doc.get("page_count", "Indexed"),
                status=doc.get("status", "Indexed"),
            )
        )
    return items


@router.get("/stats")
async def get_admin_stats(admin_user: dict = Depends(require_admin)) -> Dict[str, Any]:
    """Return real-time MongoDB knowledge base & Atlas Vector Search telemetry (Admin only)."""
    from src.vector_store import get_vector_store

    docs_coll = _get_docs_collection()
    vs = get_vector_store()
    _sync_missing_sources_to_registry(docs_coll, vs)

    total_docs = docs_coll.count_documents({})
    total_chunks = vs.count()
    indexed_sources = vs.get_indexed_sources()
    atlas_ready = vs.is_atlas_vector_index_ready()

    return {
        "total_documents": total_docs,
        "total_indexed_sources": len(indexed_sources),
        "total_chunks": total_chunks,
        "collection_name": vs.collection_name,
        "docs_collection_name": docs_coll.name,
        "vector_index_name": vs.vector_index_name,
        "atlas_vector_index_ready": atlas_ready,
        "vector_search_mode": (
            "MongoDB Atlas Vector Search"
            if atlas_ready
            else "MongoDB + NumPy Fallback (Create Atlas Vector Index)"
        ),
        "database_connected": True,
    }


@router.post("/documents/upload", status_code=status.HTTP_201_CREATED)
async def upload_document(
    file: UploadFile = File(...),
    admin_user: dict = Depends(require_admin),
):
    """Upload a technical PDF, parse text in memory, embed, and store permanently in MongoDB (Admin only)."""
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF technical documents are accepted.",
        )

    file_bytes = await file.read()
    if len(file_bytes) == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="The uploaded PDF file is empty.",
        )

    from src.chunking import chunk_pages
    from src.ingestion import extract_text_from_bytes
    from src.vector_store import get_vector_store

    # Extract text with PyMuPDF directly from memory bytes (no ephemeral disk needed)
    try:
        pages = extract_text_from_bytes(file_bytes, file.filename)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Failed to extract text from PDF: {e}",
        )

    if not pages:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"No selectable text found in '{file.filename}' (scanned/bitmap PDF).",
        )

    doc_id = f"doc_{hashlib.md5(file.filename.encode()).hexdigest()[:10]}"
    chunks = chunk_pages(pages, chunk_size=500, chunk_overlap=100, default_source=file.filename)
    for c in chunks:
        c["metadata"]["document_id"] = doc_id
        c["metadata"]["source"] = file.filename

    vs = get_vector_store()
    try:
        vs.delete_document(file.filename, document_id=doc_id)
    except Exception:
        pass

    added_chunks = vs.add_chunks(chunks)

    now = datetime.now(timezone.utc)
    docs_coll = _get_docs_collection()
    doc_record = {
        "document_id": doc_id,
        "filename": file.filename,
        "file_size": len(file_bytes),
        "upload_date": now.strftime("%Y-%m-%d %H:%M"),
        "chunk_count": added_chunks,
        "page_count": len(pages),
        "status": f"Indexed ({added_chunks} chunks)",
        "uploaded_by": str(admin_user.get("_id", "")),
        "updated_at": now,
    }
    docs_coll.update_one(
        {"document_id": doc_id},
        {"$set": doc_record, "$setOnInsert": {"created_at": now}},
        upsert=True,
    )

    return {
        "document_id": doc_id,
        "filename": file.filename,
        "chunk_count": added_chunks,
        "page_count": len(pages),
        "message": f"Successfully indexed {added_chunks} chunks from '{file.filename}' into MongoDB.",
    }


@router.delete("/documents/{document_id}")
async def delete_document(
    document_id: str,
    admin_user: dict = Depends(require_admin),
):
    """Permanently purge a document and its vector chunks from MongoDB (Admin only)."""
    docs_coll = _get_docs_collection()
    doc_info = docs_coll.find_one({"document_id": document_id})
    if not doc_info:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found in MongoDB registry.",
        )

    filename = doc_info.get("filename", "")

    from src.vector_store import get_vector_store

    vs = get_vector_store()
    try:
        vs.delete_document(filename, document_id=document_id)
    except Exception as e:
        print(f"Warning deleting chunks from MongoDB vector store: {e}")

    docs_coll.delete_one({"document_id": document_id})

    return {
        "message": f"Document '{filename}' and its vector chunks have been permanently deleted from MongoDB."
    }
