# ChatWithPDF RAG Project

A Python application for chatting with PDF documents using Retrieval-Augmented Generation (RAG).

## Project Overview

Users upload one or more PDFs, which are chunked, embedded, and stored in a vector store. Queries are answered by retrieving relevant chunks and passing them to an LLM.

## Tech Stack

- **Language**: Python 3.14.3
- **Virtual env**: `.venv` (already created)
- **LLM**: Ollama
- **Embeddings**: nomic-embed-text
- **Vector store**: ChromaDB
- **PDF parsing**: pypdf

## Project Structure

```
ChatWithPDF_RAG_Project/
├── main.py               # Entry point
├── ingest.py             # Ingestion pipeline (parse, chunk, embed, store)
├── query.py              # Query pipeline (retrieve, generate answer)
├── data/                 # RAG source documents (PDFs)
├── CLAUDE.md
├── requirements.txt
└── .venv/
```

## Setup

```powershell
# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

## Running the App

```powershell
python main.py
```

## Key Conventions

- Keep environment variables (API keys) in a `.env` file; never commit it.
- All PDF ingestion logic goes in `ingestion/`.
- All retrieval and QA logic goes in `retrieval/`.
- Tests go in `tests/`.

## Environment Variables

## Development Notes

<!-- Add notes about architecture decisions, known limitations, or gotchas here. -->

# What NOT to do
- Don't add new logic without asking.
- Don't commit secrets — use `.env`