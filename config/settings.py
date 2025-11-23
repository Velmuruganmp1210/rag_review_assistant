"""Application settings loaded from environment variables.

Values are loaded from a `.env` file if present in the project root.  The
defaults defined here are sensible for local development but should be
overridden in production via environment variables.  See `.env.example`
for documentation on each setting.
"""

import os

# Attempt to import python‑dotenv.  If not available, define a no‑op so
# this file can still be imported without the dependency.  Loading
# environment variables from a `.env` file is optional; if the package
# is missing then only existing environment variables will be used.
try:
    from dotenv import load_dotenv  # type: ignore
except ImportError:  # pragma: no cover
    def load_dotenv(*args, **kwargs):  # type: ignore
        return None

# Load environment variables from a local .env file if it exists.  This call
# will silently do nothing if the file is not present or python‑dotenv is not installed.
load_dotenv()

# MongoDB configuration
MONGO_URI: str | None = os.getenv("MONGO_URI")
DB_NAME: str = os.getenv("MONGO_DB_NAME", "chat-rag")
COLLECTION_NAME: str = os.getenv("MONGO_COLLECTION_NAME", "reviews")

# Google Cloud project configuration
GOOGLE_PROJECT_ID: str | None = os.getenv("GOOGLE_PROJECT_ID")
GOOGLE_LOCATION: str = os.getenv("GOOGLE_LOCATION", "us-central1")

# Vertex AI model names
VERTEX_MODEL_NAME: str = os.getenv("VERTEX_MODEL_NAME", "gemini-1.5-pro")
VERTEX_EMBEDDING_MODEL_NAME: str = os.getenv("VERTEX_EMBEDDING_MODEL_NAME", "textembedding-gecko@003")

# LangChain configuration
LANGCHAIN_API_KEY: str | None = os.getenv("LANGCHAIN_API_KEY")
LANGCHAIN_PROJECT: str = os.getenv("LANGCHAIN_PROJECT", "RAG_REVIEW")
LANGCHAIN_PROJECT_RETRIEVALQA: str = os.getenv("LANGCHAIN_PROJECT_RETRIEVALQA", "RAG_REVIEW_RETRIEVALQA")

# Optional overrides for data directories
RAW_REVIEWS_DIR: str = os.getenv("RAW_REVIEWS_DIR", "data/raw")
PROCESSED_DIR: str = os.getenv("PROCESSED_DIR", "data/processed")
PROCESSED_FILE: str = os.getenv("PROCESSED_FILE", "data/processed/preprocessed_reviews.txt")