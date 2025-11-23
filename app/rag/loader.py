"""Embed processed text and store vectors in MongoDB Atlas.

This module reads a directory of text files (one document per file), splits
each document into chunks, generates embeddings using Google Vertex AI and
writes the resulting vectors into a MongoDB Atlas collection configured via
`config.settings`.

Running this module as a script performs the ingestion process:

    python -m app.rag.loader
"""

from __future__ import annotations

import os
from typing import List

from google.cloud import aiplatform
from langchain_mongodb import MongoDBAtlasVectorSearch
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_google_vertexai import VertexAIEmbeddings

from rag_review_assistant.config import settings
from rag_review_assistant.app.db.database import connect_to_database


def load_documents(directory: str) -> List:
    """Load text files from a directory as LangChain documents.

    Only files matching `*.txt` are loaded.  Returns a list of LangChain
    `Document` objects.
    """
    loader = DirectoryLoader(directory, glob="*.txt", loader_cls=TextLoader)
    docs = loader.load()
    print(f"📄 Loaded {len(docs)} text file(s) from {directory}")
    return docs


def split_documents(docs: List, chunk_size: int = 1000, chunk_overlap: int = 200) -> List:
    """Split documents into overlapping chunks.

    Parameters
    ----------
    docs : list
        A list of LangChain `Document` objects.
    chunk_size : int
        Maximum number of characters per chunk.
    chunk_overlap : int
        Overlap between successive chunks.

    Returns
    -------
    list
        A list of smaller `Document` chunks.
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size, chunk_overlap=chunk_overlap
    )
    split_docs = splitter.split_documents(docs)
    print(f"🧩 Split into {len(split_docs)} chunk(s)")
    return split_docs


def embed_and_store(chunks: List) -> int:
    """Generate embeddings for document chunks and store them in MongoDB.

    Returns the number of documents inserted.
    """
    # Initialise Google Vertex AI client
    if settings.GOOGLE_PROJECT_ID is None:
        raise RuntimeError("GOOGLE_PROJECT_ID is not set. Please configure your .env file.")
    aiplatform.init(project=settings.GOOGLE_PROJECT_ID, location=settings.GOOGLE_LOCATION)

    # Configure embeddings
    embeddings = VertexAIEmbeddings(model_name=settings.VERTEX_EMBEDDING_MODEL_NAME)

    # Connect to MongoDB
    collection = connect_to_database()

    # Create vector store
    vector_store = MongoDBAtlasVectorSearch(
        embedding=embeddings,
        collection=collection,
        index_name="vector_index",
        text_key="text",
        embedding_key="embedding",
    )

    # Insert documents
    result = vector_store.add_documents(chunks)
    return len(result)


def main() -> None:
    processed_dir = settings.PROCESSED_DIR
    docs = load_documents(processed_dir)
    chunks = split_documents(docs)
    inserted = embed_and_store(chunks)
    print(f"✅ Imported {inserted} documents into the MongoDB Atlas vector store")


if __name__ == "__main__":
    main()