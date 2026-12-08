"""One-time migration script to copy existing local ChromaDB chunks and
documents_registry.json metadata into MongoDB Atlas.
"""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys

# Ensure project root is on sys.path
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

import chromadb
from chromadb.config import Settings
from pymongo import UpdateOne

from backend.config import (
    get_mongodb_chunks_collection_name,
    get_mongodb_docs_collection_name,
)
from backend.database import get_db, init_indexes
from src.vector_store import get_vector_store

CHROMA_DIR = ROOT_DIR / "data" / "chroma_db"
CHROMA_COLLECTION = "textile_knowledge"
REGISTRY_PATH = ROOT_DIR / "data" / "documents_registry.json"


def migrate() -> None:
    db = get_db()
    init_indexes(db)

    docs_coll = db[get_mongodb_docs_collection_name()]
    chunks_coll = db[get_mongodb_chunks_collection_name()]
    now = datetime.now(timezone.utc)

    # 1. Migrate documents_registry.json -> MongoDB `documents` collection
    registry = {}
    if REGISTRY_PATH.exists():
        with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
            registry = json.load(f)

    filename_to_doc_id = {}
    if registry:
        doc_ops = []
        for doc_id, info in registry.items():
            filename = info.get("filename", "")
            if filename:
                filename_to_doc_id[filename] = doc_id
            record = {
                "document_id": doc_id,
                "filename": filename,
                "file_size": info.get("file_size", 0),
                "upload_date": info.get("upload_date", now.strftime("%Y-%m-%d %H:%M")),
                "chunk_count": info.get("chunk_count", 0),
                "page_count": info.get("page_count", "Indexed"),
                "status": info.get("status", "Indexed"),
                "updated_at": now,
            }
            doc_ops.append(
                UpdateOne(
                    {"document_id": doc_id},
                    {"$set": record, "$setOnInsert": {"created_at": now}},
                    upsert=True,
                )
            )
        if doc_ops:
            docs_coll.bulk_write(doc_ops, ordered=False)
            print(f"Migrated {len(doc_ops)} document metadata records into '{docs_coll.name}'.")

    # 2. Migrate ChromaDB chunks + embeddings -> MongoDB `document_chunks` collection
    if CHROMA_DIR.exists():
        chroma_client = chromadb.PersistentClient(
            path=str(CHROMA_DIR),
            settings=Settings(anonymized_telemetry=False),
        )
        try:
            chroma_coll = chroma_client.get_collection(CHROMA_COLLECTION)
        except Exception as e:
            print(f"Chroma collection '{CHROMA_COLLECTION}' not found: {e}")
            chroma_coll = None

        if chroma_coll is not None:
            total = chroma_coll.count()
            print(f"Found {total} chunks in local ChromaDB '{CHROMA_COLLECTION}'.")
            data = chroma_coll.get(include=["documents", "metadatas", "embeddings"])
            ids = data.get("ids", [])
            texts = data.get("documents", [])
            metas = data.get("metadatas", [])
            embeddings = data.get("embeddings", [])

            chunk_ops = []
            for chunk_id, text, meta, emb in zip(ids, texts, metas, embeddings):
                meta = dict(meta or {})
                source = meta.get("source", "")
                doc_id = meta.get("document_id") or filename_to_doc_id.get(source)
                if not doc_id and source:
                    doc_id = f"doc_{hashlib.md5(source.encode()).hexdigest()[:10]}"
                meta["document_id"] = doc_id or ""

                emb_list = emb.tolist() if hasattr(emb, "tolist") else [float(x) for x in emb]
                doc = {
                    "chunk_id": chunk_id,
                    "document_id": meta["document_id"],
                    "source": source,
                    "page_number": meta.get("page_number", 1),
                    "chunk_index": meta.get("chunk_index", 0),
                    "char_count": meta.get("char_count", len(text or "")),
                    "text": text or "",
                    "embedding": emb_list,
                    "metadata": meta,
                    "updated_at": now,
                }
                chunk_ops.append(UpdateOne({"chunk_id": chunk_id}, {"$set": doc}, upsert=True))

            batch_size = 200
            for i in range(0, len(chunk_ops), batch_size):
                chunks_coll.bulk_write(chunk_ops[i : i + batch_size], ordered=False)
                print(f"  Upserted chunks {i + 1}-{min(i + batch_size, len(chunk_ops))} / {len(chunk_ops)}")

            print(f"Total chunks in MongoDB '{chunks_coll.name}': {chunks_coll.count_documents({})}")
    else:
        print(f"No local ChromaDB directory found at {CHROMA_DIR}.")

    # 3. Attempt Atlas Vector Search index creation
    vs = get_vector_store()
    ok, msg = vs.ensure_vector_search_index()
    print(f"Vector Search Index check: {msg}")


if __name__ == "__main__":
    migrate()
