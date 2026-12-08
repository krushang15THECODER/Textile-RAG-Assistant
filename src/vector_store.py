from datetime import datetime, timezone
from pathlib import Path
import time
from typing import Any, Dict, List, Optional, Tuple
import numpy as np
import pymongo
from pymongo import UpdateOne

from backend.config import (
    get_mongodb_chunks_collection_name,
    get_mongodb_vector_index_name,
)
from backend.database import get_db
from src.embeddings import EMBEDDING_DIM, embed_query, embed_texts

DEFAULT_PERSIST_DIR = Path("data") / "chroma_db"
DEFAULT_COLLECTION_NAME = get_mongodb_chunks_collection_name()
DEFAULT_VECTOR_INDEX_NAME = get_mongodb_vector_index_name()

_MOCK_CLIENTS: Dict[str, Any] = {}


def _is_mongomock_collection(coll: Any) -> bool:
    return type(coll.database.client).__module__.startswith("mongomock")


def _normalize_vector(vec: List[float]) -> np.ndarray:
    arr = np.asarray(vec, dtype=np.float32)
    norm = np.linalg.norm(arr)
    if norm > 1e-12:
        return arr / norm
    return arr


class VectorStoreManager:
    """Manages persistent MongoDB vector storage and Atlas Vector Search querying."""

    def __init__(
        self,
        persist_dir: Path = DEFAULT_PERSIST_DIR,
        collection_name: Optional[str] = None,
        db: Optional[Any] = None,
        vector_index_name: Optional[str] = None,
    ):
        self.persist_dir = Path(persist_dir)
        self.collection_name = collection_name or get_mongodb_chunks_collection_name()
        self.vector_index_name = vector_index_name or get_mongodb_vector_index_name()
        self._fixed_db = db
        self._isolated_key: Optional[str] = None
        self._atlas_index_ready: Optional[bool] = None
        self._atlas_index_checked_at: float = 0.0

        if self._fixed_db is None and self.persist_dir.resolve() != DEFAULT_PERSIST_DIR.resolve():
            # Isolated in-memory store for unit tests & evaluation runs
            self._isolated_key = str(self.persist_dir.resolve())

    def _get_db_instance(self) -> Any:
        if self._fixed_db is not None:
            return self._fixed_db
        if self._isolated_key is not None:
            if self._isolated_key not in _MOCK_CLIENTS:
                import mongomock
                _MOCK_CLIENTS[self._isolated_key] = mongomock.MongoClient()
            return _MOCK_CLIENTS[self._isolated_key]["isolated_vector_db"]
        return get_db()

    def _get_collection(self) -> Any:
        db = self._get_db_instance()
        return db[self.collection_name]

    def get_vector_index_definition(self) -> Dict[str, Any]:
        """Return the MongoDB Atlas Vector Search index JSON definition."""
        return {
            "fields": [
                {
                    "type": "vector",
                    "path": "embedding",
                    "numDimensions": EMBEDDING_DIM,
                    "similarity": "cosine",
                },
                {"type": "filter", "path": "source"},
                {"type": "filter", "path": "document_id"},
            ]
        }

    def is_atlas_vector_index_ready(self, force_refresh: bool = False) -> bool:
        """Check whether the MongoDB Atlas Vector Search index exists and is queryable."""
        coll = self._get_collection()
        if _is_mongomock_collection(coll):
            return False

        if self._atlas_index_ready is True and not force_refresh:
            return True

        now = time.monotonic()
        if not force_refresh and self._atlas_index_ready is False and (now - self._atlas_index_checked_at) < 30.0:
            return False

        self._atlas_index_checked_at = now
        try:
            indexes = list(coll.list_search_indexes(name=self.vector_index_name))
            for idx in indexes:
                if idx.get("name") == self.vector_index_name:
                    if idx.get("queryable") is True or idx.get("status") == "READY":
                        self._atlas_index_ready = True
                        return True
            self._atlas_index_ready = False
        except Exception:
            self._atlas_index_ready = False
        return False

    def ensure_vector_search_index(self) -> Tuple[bool, str]:
        """Create the Atlas Vector Search index programmatically if supported and missing."""
        coll = self._get_collection()
        if _is_mongomock_collection(coll):
            return False, "Mock database in use; Atlas Vector Search index skipped."

        try:
            existing = list(coll.list_search_indexes(name=self.vector_index_name))
            for idx in existing:
                if idx.get("name") == self.vector_index_name:
                    status = idx.get("status", "UNKNOWN")
                    queryable = idx.get("queryable", False)
                    if queryable or status == "READY":
                        self._atlas_index_ready = True
                    return True, f"Atlas Vector Search index '{self.vector_index_name}' already exists (status={status}, queryable={queryable})."
        except Exception as list_err:
            return False, f"Unable to inspect Atlas search indexes: {list_err}"

        try:
            from pymongo.operations import SearchIndexModel

            model = SearchIndexModel(
                definition=self.get_vector_index_definition(),
                name=self.vector_index_name,
                type="vectorSearch",
            )
            coll.create_search_index(model=model)
            self._atlas_index_ready = False
            self._atlas_index_checked_at = 0.0
            return True, f"Created Atlas Vector Search index '{self.vector_index_name}' (building asynchronously in Atlas)."
        except Exception as create_err:
            return False, f"Programmatic search index creation unavailable ({create_err}). Create '{self.vector_index_name}' in MongoDB Atlas UI."

    def add_chunks(self, chunks: List[Dict[str, Any]]) -> int:
        """Embed and upsert document chunks into the MongoDB collection."""
        if not chunks:
            return 0

        coll = self._get_collection()
        texts = [c["text"] for c in chunks]
        embeddings = embed_texts(texts)
        now = datetime.now(timezone.utc)

        is_mock = _is_mongomock_collection(coll)
        ops: List[UpdateOne] = []
        docs_to_write: List[Dict[str, Any]] = []
        for chunk, emb in zip(chunks, embeddings):
            chunk_id = chunk["chunk_id"]
            meta = dict(chunk.get("metadata", {}))
            source = meta.get("source", "")
            document_id = meta.get("document_id", "")
            page_number = meta.get("page_number", 1)
            chunk_index = meta.get("chunk_index", 0)
            char_count = meta.get("char_count", len(chunk["text"]))

            doc = {
                "chunk_id": chunk_id,
                "document_id": document_id,
                "source": source,
                "page_number": page_number,
                "chunk_index": chunk_index,
                "char_count": char_count,
                "text": chunk["text"],
                "embedding": [float(x) for x in emb],
                "metadata": meta,
                "updated_at": now,
            }
            if is_mock:
                docs_to_write.append(doc)
            else:
                ops.append(UpdateOne({"chunk_id": chunk_id}, {"$set": doc}, upsert=True))

        if is_mock:
            # mongomock's BulkOperationBuilder lacks pymongo 4.19's `sort` parameter
            for doc in docs_to_write:
                coll.update_one({"chunk_id": doc["chunk_id"]}, {"$set": doc}, upsert=True)
        else:
            batch_size = 200
            for i in range(0, len(ops), batch_size):
                coll.bulk_write(ops[i : i + batch_size], ordered=False)

        return len(chunks)

    def _query_atlas_vector_search(
        self,
        coll: Any,
        query_vec: List[float],
        top_k: int,
        source_filter: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        vector_search_stage: Dict[str, Any] = {
            "$vectorSearch": {
                "index": self.vector_index_name,
                "path": "embedding",
                "queryVector": [float(x) for x in query_vec],
                "numCandidates": max(top_k * 20, 100),
                "limit": top_k,
            }
        }
        if source_filter:
            vector_search_stage["$vectorSearch"]["filter"] = {"source": source_filter}

        pipeline = [
            vector_search_stage,
            {
                "$project": {
                    "_id": 0,
                    "chunk_id": 1,
                    "text": 1,
                    "metadata": 1,
                    "embedding": 1,
                }
            },
        ]

        q_norm = _normalize_vector(query_vec)
        docs = list(coll.aggregate(pipeline))
        retrieved: List[Dict[str, Any]] = []
        for doc in docs:
            emb = doc.get("embedding") or []
            if len(emb) == len(q_norm):
                d_norm = _normalize_vector(emb)
                cos_sim = float(np.dot(q_norm, d_norm))
            else:
                cos_sim = 0.0
            similarity = max(0.0, min(1.0, cos_sim))
            distance = max(0.0, 1.0 - similarity)
            retrieved.append({
                "chunk_id": doc.get("chunk_id"),
                "text": doc.get("text", ""),
                "metadata": doc.get("metadata", {}),
                "distance": round(distance, 6),
                "similarity": round(similarity, 4),
            })

        retrieved.sort(key=lambda x: x["similarity"], reverse=True)
        return retrieved[:top_k]

    def _query_numpy_fallback(
        self,
        coll: Any,
        query_vec: List[float],
        top_k: int,
        source_filter: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        query_filter: Dict[str, Any] = {"source": source_filter} if source_filter else {}
        projection = {"_id": 0, "chunk_id": 1, "text": 1, "metadata": 1, "embedding": 1}
        docs = list(coll.find(query_filter, projection))
        if not docs:
            return []

        q_norm = _normalize_vector(query_vec)
        valid_docs = [d for d in docs if d.get("embedding")]
        if not valid_docs:
            return []

        matrix = np.asarray([d["embedding"] for d in valid_docs], dtype=np.float32)
        norms = np.linalg.norm(matrix, axis=1, keepdims=True)
        matrix_norm = matrix / np.clip(norms, a_min=1e-12, a_max=None)
        sims = np.dot(matrix_norm, q_norm)

        k = min(top_k, len(valid_docs))
        top_indices = np.argsort(sims)[::-1][:k]

        retrieved: List[Dict[str, Any]] = []
        for idx in top_indices:
            doc = valid_docs[int(idx)]
            similarity = max(0.0, min(1.0, float(sims[int(idx)])))
            distance = max(0.0, 1.0 - similarity)
            retrieved.append({
                "chunk_id": doc.get("chunk_id"),
                "text": doc.get("text", ""),
                "metadata": doc.get("metadata", {}),
                "distance": round(distance, 6),
                "similarity": round(similarity, 4),
            })

        return retrieved

    def query(
        self,
        query_text: str,
        top_k: int = 4,
        source_filter: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        """Perform semantic similarity search against indexed chunks in MongoDB."""
        if not query_text or not query_text.strip():
            return []

        coll = self._get_collection()
        if coll.count_documents({}) == 0:
            return []

        query_vec = embed_query(query_text)

        if self.is_atlas_vector_index_ready():
            try:
                return self._query_atlas_vector_search(
                    coll=coll,
                    query_vec=query_vec,
                    top_k=top_k,
                    source_filter=source_filter,
                )
            except Exception as vs_err:
                print(f"[VectorStore] Atlas $vectorSearch error, using NumPy fallback: {vs_err}")

        return self._query_numpy_fallback(
            coll=coll,
            query_vec=query_vec,
            top_k=top_k,
            source_filter=source_filter,
        )

    def delete_document(self, source: str, document_id: Optional[str] = None) -> int:
        """Remove chunks matching source or document_id."""
        coll = self._get_collection()
        if document_id:
            coll.delete_many({"document_id": document_id})
        if source:
            coll.delete_many({"source": source})
        return self.count()

    def delete_by_document_id(self, document_id: str) -> int:
        """Remove chunks matching a specific document_id."""
        coll = self._get_collection()
        coll.delete_many({"document_id": document_id})
        return self.count()

    def get_document_chunks_count(self, document_id: Optional[str] = None, source: Optional[str] = None) -> int:
        """Count chunks matching document_id or source."""
        coll = self._get_collection()
        if document_id:
            return coll.count_documents({"document_id": document_id})
        if source:
            return coll.count_documents({"source": source})
        return 0

    def count(self) -> int:
        """Return total chunks in collection."""
        coll = self._get_collection()
        return coll.count_documents({})

    def get_indexed_sources(self) -> List[str]:
        """Return sorted list of unique source filenames in collection."""
        coll = self._get_collection()
        sources = coll.distinct("source")
        return sorted([s for s in sources if isinstance(s, str) and s.strip()])

    def reset(self) -> None:
        """Delete all chunks in the collection."""
        coll = self._get_collection()
        coll.delete_many({})


_default_vector_store: Optional[VectorStoreManager] = None


def get_vector_store(
    persist_dir: Path = DEFAULT_PERSIST_DIR,
    collection_name: Optional[str] = None,
) -> VectorStoreManager:
    global _default_vector_store
    if persist_dir == DEFAULT_PERSIST_DIR and collection_name is None:
        if _default_vector_store is None:
            _default_vector_store = VectorStoreManager(
                persist_dir=persist_dir,
                collection_name=get_mongodb_chunks_collection_name(),
            )
        return _default_vector_store
    return VectorStoreManager(persist_dir=persist_dir, collection_name=collection_name)
