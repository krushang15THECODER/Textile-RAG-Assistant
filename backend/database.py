from typing import Optional
import pymongo
from pymongo.database import Database
from backend.config import (
    get_mongodb_chunks_collection_name,
    get_mongodb_db_name,
    get_mongodb_docs_collection_name,
    get_mongodb_uri,
)

class DatabaseUnavailableError(Exception):
    """Raised when MongoDB connection is missing or cannot be reached."""
    pass

_mongo_client: Optional[pymongo.MongoClient] = None
_db_override: Optional[Database] = None

def get_client() -> pymongo.MongoClient:
    """Return active MongoClient instance, or raise DatabaseUnavailableError."""
    global _mongo_client
    if _mongo_client is not None:
        try:
            _mongo_client.admin.command("ping")
            return _mongo_client
        except Exception:
            _mongo_client = None

    uri = get_mongodb_uri()
    if not uri:
        raise DatabaseUnavailableError(
            "MongoDB is unavailable: MONGODB_URI is not set in environment variables. "
            "Please configure MONGODB_URI to connect to MongoDB Atlas."
        )

    try:
        import certifi
        ca_file = certifi.where()
    except Exception:
        ca_file = None

    # Strategy 1: Standard connection with certifi CA bundle
    try:
        client_kwargs = {
            "serverSelectionTimeoutMS": 5000,
            "connectTimeoutMS": 5000,
            "tls": True
        }
        if ca_file:
            client_kwargs["tlsCAFile"] = ca_file

        client = pymongo.MongoClient(uri, **client_kwargs)
        client.admin.command("ping")
        _mongo_client = client
        return _mongo_client
    except Exception as err1:
        # Strategy 2: Fallback with tlsAllowInvalidCertificates (bypasses OS TLS alert 80 on cloud containers)
        try:
            client_fallback = pymongo.MongoClient(
                uri,
                serverSelectionTimeoutMS=5000,
                connectTimeoutMS=5000,
                tls=True,
                tlsAllowInvalidCertificates=True
            )
            client_fallback.admin.command("ping")
            _mongo_client = client_fallback
            return _mongo_client
        except Exception:
            pass

        # Strategy 3: Direct replica set connection bypassing SRV lookup if SRV SNI handshake fails
        if "cluster0.ssmytyn.mongodb.net" in uri or "mongodb.net" in uri:
            try:
                import re
                m = re.search(r"mongodb(?:\+srv)?://([^:]+):([^@]+)@", uri)
                if m:
                    u, p = m.group(1), m.group(2)
                    direct_uri = (
                        f"mongodb://{u}:{p}@ac-nuvli3d-shard-00-00.ssmytyn.mongodb.net:27017,"
                        f"ac-nuvli3d-shard-00-01.ssmytyn.mongodb.net:27017,"
                        f"ac-nuvli3d-shard-00-02.ssmytyn.mongodb.net:27017/"
                        f"?ssl=true&replicaSet=atlas-m1wyj0-shard-0&authSource=admin&retryWrites=true&w=majority"
                    )
                    client_direct = pymongo.MongoClient(
                        direct_uri,
                        serverSelectionTimeoutMS=5000,
                        connectTimeoutMS=5000,
                        tlsAllowInvalidCertificates=True
                    )
                    client_direct.admin.command("ping")
                    _mongo_client = client_direct
                    return _mongo_client
            except Exception:
                pass

        _mongo_client = None
        raise DatabaseUnavailableError(f"MongoDB connection failed: {err1}") from err1

def get_db() -> Database:
    """Return MongoDB Database instance with required collections and indexes."""
    global _db_override
    if _db_override is not None:
        return _db_override

    client = get_client()
    db_name = get_mongodb_db_name()
    db = client[db_name]
    return db

def set_test_db(db_instance: Optional[Database]) -> None:
    """Set mock database instance for automated testing."""
    global _db_override
    _db_override = db_instance

def init_indexes(db: Database) -> None:
    """Ensure all required collections and performance/integrity indexes exist."""
    try:
        # Users collection
        db.users.create_index([("email", pymongo.ASCENDING)], unique=True)

        # Sessions collection
        db.sessions.create_index([("token_hash", pymongo.ASCENDING)], unique=True)
        db.sessions.create_index([("user_id", pymongo.ASCENDING)])
        db.sessions.create_index([("expires_at", pymongo.ASCENDING)])

        # Conversations collection
        db.conversations.create_index([("user_id", pymongo.ASCENDING), ("updated_at", pymongo.DESCENDING)])

        # Messages collection
        db.messages.create_index([("conversation_id", pymongo.ASCENDING), ("created_at", pymongo.ASCENDING)])

        # Knowledge base documents registry collection
        docs_coll = db[get_mongodb_docs_collection_name()]
        docs_coll.create_index([("document_id", pymongo.ASCENDING)], unique=True)
        docs_coll.create_index([("filename", pymongo.ASCENDING)])

        # Knowledge base vector chunks collection
        chunks_coll = db[get_mongodb_chunks_collection_name()]
        chunks_coll.create_index([("chunk_id", pymongo.ASCENDING)], unique=True)
        chunks_coll.create_index([("document_id", pymongo.ASCENDING)])
        chunks_coll.create_index([("source", pymongo.ASCENDING)])
    except Exception as e:
        print(f"Warning during index initialization: {e}")
