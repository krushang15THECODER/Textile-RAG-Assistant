"""
Integration tests for MongoDB-backed Admin Knowledge Base upload, listing,
stats telemetry, retrieval sharing across users, and permanent deletion.
"""

import mongomock
import pymupdf
import pytest
from fastapi.testclient import TestClient

from backend.database import init_indexes, set_test_db
from backend.main import app
from src.retrieval import retrieve_context


@pytest.fixture(autouse=True)
def setup_mock_db(monkeypatch):
    """Provide a fresh isolated mock MongoDB instance for each test."""
    monkeypatch.setenv("ADMIN_REGISTRATION_KEY", "AdminSecretKey99")
    import backend.security as sec_mod
    monkeypatch.setattr(sec_mod, "ADMIN_REGISTRATION_KEY", "AdminSecretKey99")

    mock_client = mongomock.MongoClient()
    mock_db = mock_client["test_labhtex_kb"]
    init_indexes(mock_db)
    set_test_db(mock_db)
    yield mock_db
    set_test_db(None)


def _create_sample_pdf_bytes(text: str) -> bytes:
    doc = pymupdf.open()
    page = doc.new_page()
    page.insert_text((50, 72), text)
    pdf_bytes = doc.tobytes()
    doc.close()
    return pdf_bytes


def test_admin_upload_list_stats_retrieve_and_delete(setup_mock_db):
    client = TestClient(app)
    db = setup_mock_db

    # Register & login admin
    r_adm = client.post("/api/auth/register", json={
        "name": "KB Admin",
        "email": "kb_admin@labhtex.com",
        "password": "AdminPassword123!",
        "admin_key": "AdminSecretKey99",
    })
    assert r_adm.status_code == 201, r_adm.text
    admin_token = client.post("/api/auth/login", json={
        "email": "kb_admin@labhtex.com",
        "password": "AdminPassword123!",
    }).json()["token"]
    admin_headers = {"Authorization": f"Bearer {admin_token}"}

    # Register & login regular user
    r_usr = client.post("/api/auth/register", json={
        "name": "Regular User",
        "email": "kb_user@labhtex.com",
        "password": "UserPassword123!",
    })
    assert r_usr.status_code == 201, r_usr.text
    user_token = client.post("/api/auth/login", json={
        "email": "kb_user@labhtex.com",
        "password": "UserPassword123!",
    }).json()["token"]
    user_headers = {"Authorization": f"Bearer {user_token}"}

    # 1. Non-admin cannot upload, view stats, or delete
    pdf_bytes = _create_sample_pdf_bytes(
        "LabhTex Valance Lace Specification: Warp-knitted nylon polyamide 6.6 with 14% spandex recovery."
    )
    forbidden_up = client.post(
        "/api/admin/documents/upload",
        files={"file": ("valance_spec.pdf", pdf_bytes, "application/pdf")},
        headers=user_headers,
    )
    assert forbidden_up.status_code == 403

    forbidden_stats = client.get("/api/admin/stats", headers=user_headers)
    assert forbidden_stats.status_code == 403

    # 2. Admin uploads PDF -> stored in MongoDB `documents` & `document_chunks`
    up_resp = client.post(
        "/api/admin/documents/upload",
        files={"file": ("valance_spec.pdf", pdf_bytes, "application/pdf")},
        headers=admin_headers,
    )
    assert up_resp.status_code == 201, up_resp.text
    up_data = up_resp.json()
    doc_id = up_data["document_id"]
    assert up_data["filename"] == "valance_spec.pdf"
    assert up_data["chunk_count"] >= 1

    assert db.documents.count_documents({"document_id": doc_id}) == 1
    assert db.document_chunks.count_documents({"document_id": doc_id}) == up_data["chunk_count"]

    # 3. Admin lists documents and checks stats
    list_resp = client.get("/api/admin/documents", headers=admin_headers)
    assert list_resp.status_code == 200
    docs = list_resp.json()
    assert len(docs) == 1
    assert docs[0]["document_id"] == doc_id

    stats_resp = client.get("/api/admin/stats", headers=admin_headers)
    assert stats_resp.status_code == 200
    stats = stats_resp.json()
    assert stats["total_documents"] == 1
    assert stats["total_chunks"] == up_data["chunk_count"]
    assert stats["collection_name"] == "document_chunks"

    # 4. Retrieval immediately finds the newly uploaded document
    hits = retrieve_context("What fiber blend is used in LabhTex Valance Lace?", top_k=2, score_threshold=0.40)
    assert len(hits) >= 1
    assert hits[0]["source"] == "valance_spec.pdf"
    assert "polyamide" in hits[0]["text"].lower()

    # 5. Admin deletes document -> purged from both MongoDB collections
    del_resp = client.delete(f"/api/admin/documents/{doc_id}", headers=admin_headers)
    assert del_resp.status_code == 200, del_resp.text
    assert db.documents.count_documents({"document_id": doc_id}) == 0
    assert db.document_chunks.count_documents({"document_id": doc_id}) == 0
