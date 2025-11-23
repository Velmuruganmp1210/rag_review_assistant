"""MongoDB connection utility.

This module defines a function to connect to a MongoDB Atlas database and return
the collection used for storing RAG embeddings.  It reads connection
information from the `config.settings` module so that secrets are kept out
of source code.
"""

from pymongo import MongoClient
from rag_review_assistant.config import settings


def connect_to_database():
    """Connect to MongoDB and return the configured collection.

    The connection URI, database name and collection name are taken from
    environment variables via `config.settings`.  The connection is tested
    with a ping before returning the collection.  If the ping fails the
    exception is re‑raised so callers know the configuration is invalid.

    Returns
    -------
    pymongo.collection.Collection
        The MongoDB collection ready for inserts and queries.
    """
    if settings.MONGO_URI is None:
        raise RuntimeError("MONGO_URI is not set. Please configure your .env file.")

    client = MongoClient(settings.MONGO_URI)
    try:
        # Simple ping to verify connectivity
        client.admin.command("ping")
        print("✅ Connected to MongoDB Atlas")
    except Exception as exc:
        print(f"❌ MongoDB connection failed: {exc}")
        raise

    db = client[settings.DB_NAME]
    collection = db[settings.COLLECTION_NAME]
    return collection