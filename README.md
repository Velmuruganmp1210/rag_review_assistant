# RAG Review Analysis Assistant

This repository demonstrates a **retrieval‑augmented generation (RAG)** pipeline for analysing and chatting about app reviews using a MongoDB Atlas vector store and Google Vertex AI models.  
It turns a basic proof‑of‑concept into a **production‑ready portfolio project** with a clear structure, configuration via environment variables and reproducible setup.

## Features

* **Data preprocessing** – loads raw JSON review dumps, cleans and tokenises the text and writes it to a processed corpus.
* **Vector store ingestion** – splits the processed corpus into overlapping chunks, embeds each chunk with Google Vertex AI embeddings and stores the vectors in a MongoDB Atlas collection via `langchain_mongodb`.
* **Conversational interface** – exposes a retrieval‑augmented chat bot backed by Google Vertex AI’s chat model and a Gradio UI.  The bot supports history‑aware question reformulation and responds only using information contained in your knowledge base.
* **Environment‑driven configuration** – all credentials, project IDs and collection names are read from a `.env` file so you never commit secrets to source control.
* **Modular structure** – code is organised into small, testable modules under `app/` for ingestion, database access, RAG logic and UI.

## Project structure

```
rag_review_assistant/
├── app/
│   ├── __init__.py
│   ├── db/
│   │   ├── __init__.py
│   │   └── database.py      # MongoDB connection helper
│   ├── ingestion/
│   │   ├── __init__.py
│   │   └── extract_reviews.py  # Preprocess raw JSON reviews
│   ├── rag/
│   │   ├── __init__.py
│   │   ├── loader.py        # Load processed text into vector store
│   │   └── chat_with_history.py  # RAG logic and response generation
│   └── ui/
│       ├── __init__.py
│       └── gradio_app.py     # Gradio based chat interface
├── config/
│   ├── __init__.py
│   └── settings.py           # Loads environment variables
├── data/
│   ├── processed/            # Location for processed text corpus
│   │   └── preprocessed_reviews.txt
│   └── raw/                  # Raw JSON review dumps
├── .env.example              # Sample environment configuration
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## Getting started

1. **Install dependencies**

   Create and activate a virtual environment, then install the requirements:

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows use `.venv\Scripts\activate`
   pip install -r requirements.txt
   ```

2. **Create your `.env` file**

   Copy `.env.example` to `.env` and fill in the values for your MongoDB Atlas connection string, database/collection names, Google project and location and your LangChain API key.  None of these values are committed to the repository.

3. **Download or add your raw reviews**

   Place your raw JSON review dumps into `data/raw/`.  Each file should contain a JSON object with a `reviews` array similar to the Google Play Reviews export format.  The existing files in this repository are example datasets.

4. **Preprocess the reviews**

   Run the ingestion script to clean and tokenise the text.  It writes a single text file into `data/processed/`:

   ```bash
   python -m rag_review_assistant.app.ingestion.extract_reviews
   ```

   You can customise the input and output locations by setting the environment variables `RAW_REVIEWS_DIR` and `PROCESSED_FILE` before running.

5. **Ingest the processed corpus into MongoDB Atlas**

   Once the processed corpus is ready, embed the text and upload it to your MongoDB Atlas vector index:

   ```bash
   python -m rag_review_assistant.app.rag.loader
   ```

   This will initialise the Google Vertex AI client using your project/region and store each text chunk’s embedding in MongoDB.

6. **Launch the chat interface**

   Finally, start the Gradio UI to chat with your reviews assistant:

   ```bash
   python -m rag_review_assistant.app.ui.gradio_app
   ```

   The interface exposes a simple chat box.  The underlying model reformulates each question using the chat history, performs a similarity search over the vector store, and generates a response based solely on the retrieved context.  When no relevant information is found, it politely replies “No answer”.

## Environment variables

The project reads all sensitive configuration from environment variables.  A sample `.env.example` file is provided.  At minimum you must set the following:

| Variable | Description |
|---|---|
| `MONGO_URI` | MongoDB Atlas connection string with credentials |
| `MONGO_DB_NAME` | Name of the database to use |
| `MONGO_COLLECTION_NAME` | Name of the collection containing your review embeddings |
| `GOOGLE_PROJECT_ID` | Google Cloud project ID |
| `GOOGLE_LOCATION` | Google Cloud region (default `us-central1`) |
| `VERTEX_MODEL_NAME` | Vertex AI chat model (default `gemini-1.5-pro`) |
| `VERTEX_EMBEDDING_MODEL_NAME` | Vertex AI embedding model (default `textembedding-gecko@003`) |
| `LANGCHAIN_API_KEY` | Your LangChain API key |
| `LANGCHAIN_PROJECT` | Name of your LangChain project |
| `LANGCHAIN_PROJECT_RETRIEVALQA` | Separate LangChain project for the retrieval QA chain |

Optional overrides include `RAW_REVIEWS_DIR` and `PROCESSED_FILE` which control the default locations for ingestion and `PROCESSED_DIR` which controls where the loader reads processed text from.

