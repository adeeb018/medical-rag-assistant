# Medical RAG Assistant

A Retrieval-Augmented Generation (RAG) assistant that answers medical questions using clinical guideline PDFs. The system combines **Docling** for document parsing, **hybrid retrieval (Dense Search + BM25)**, **Cross-Encoder reranking**, and a **local Large Language Model (LLM)** running on Ollama to generate grounded, context-aware responses.

Version 1 focuses on **born-digital PDF documents** containing **text and tables**. OCR and image understanding are intentionally disabled.

---

# Features

- PDF ingestion using Docling
- Hybrid retrieval (Dense Search + BM25)
- Reciprocal Rank Fusion (RRF)
- Cross-Encoder reranking
- Context consolidation using adjacent chunks
- Local LLM inference using Ollama
- Qdrant vector database
- Automatic PDF-level duplicate removal
- Automatic chunk-level duplicate removal
- Table-aware chunk enrichment
- FastAPI REST API
- Dockerized deployment
- Offline inference after initial model download

---

# Architecture

```
                    User Question
                          │
                          ▼
                 Embedding Model
                          │
                          ▼
               Dense Search (Qdrant)
                          │
             ┌────────────┴────────────┐
             ▼                         ▼
       BM25 Retrieval          Dense Retrieval
             └────────────┬────────────┘
                          ▼
             Reciprocal Rank Fusion
                          ▼
              Cross-Encoder Reranker
                          ▼
                 Context Construction
                          ▼
                Ollama (Llama 3.2)
                          ▼
                    Generated Answer
```

---

## Tech Stack

| Component          | Technology             |
| ------------------ | ---------------------- |
| Backend            | FastAPI                |
| Vector Database    | Qdrant                 |
| Embedding Model    | BAAI/bge-small-en-v1.5 |
| Reranker           | BAAI/bge-reranker-base |
| LLM                | Ollama (Llama 3.2)     |
| Keyword Retrieval  | BM25                   |
| Dependency Manager | uv                     |
| Containerization   | Docker                 |

---

## Project Structure

```
medical-rag-assistant/
│
├── data/
│   ├── bm25/
│   ├── chunks/
│   ├── parsed/
│   └── pdfs/
│
├── src/
│   ├── api/
│   ├── config/
│   ├── core/
│   │   ├── generation/
│   │   ├── ingestion/
│   │   ├── retrieval/
│   │   └── reranking/
│   ├── evaluation/
│   └── utils/
│
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── uv.lock
└── README.md
```

---

# Data Source

The system is designed to work with clinical guideline PDFs from trusted medical organizations.

During development and testing, the ingestion pipeline was evaluated using **approximately 60 publicly available guideline PDFs** obtained from:

- NICE Guidelines
- WHO Guidelines

These PDF files are **not included in this repository**.

To index your own documents, place guideline PDFs inside:

```text
data/pdfs/
```

and run the ingestion pipeline.

---

# Prerequisites

Before running the project, install:

- Python 3.13+
- Docker Desktop
- Ollama
- uv

---

## Clone the Repository

```bash

git clone https://github.com/adeeb018/medical-rag-assistant.git
cd medical-rag-assistant
git checkout dockerization-backend
```

---

## Install Dependencies

```bash
uv sync --extra cpu
```

For ingestion utilities:

```bash
uv sync --group ingest --extra cpu
```

---

## Running the Project (Local Development)

## Start Qdrant

```bash
docker compose up qdrant
```

---

## Start Ollama

```bash
ollama serve
```

Download the model if required:

```bash
ollama pull llama3.2
```

---

## Run the API

```bash
uv run uvicorn src.api.main:app --reload
```

The API will be available at:

```
http://localhost:8000
```

Swagger UI:

```
http://localhost:8000/docs
```

---

## Running with Docker

Build and start all services:

```bash
docker compose build --no-cache
```

Run the services:

```bash
docker compose up
```

The application will be available at:

```
http://localhost:8000
```

Swagger UI:

```
http://localhost:8000/docs
```

---

## Ingestion Pipeline

The repository does **not** include the guideline PDFs.

To ingest your own documents:

1. Place PDFs inside

```
data/pdfs/
```

2. Run

```bash
uv run -m src.core.ingestion.processor
```

The ingestion pipeline performs:

- Parse PDFs using Docling
- Normalize document structure
- Remove duplicate PDF files (SHA-256)
- Generate semantic chunks using HybridChunker
- Enrich chunks with document metadata
- Attach table content to text chunks
- Remove duplicate chunks
- Generate embeddings
- Build the BM25 index
- Upload vectors to Qdrant

---

# Retrieval Pipeline

For every user query, the system performs:

1. Generate query embedding.
2. Dense retrieval from Qdrant.
3. BM25 keyword retrieval.
4. Merge rankings using Reciprocal Rank Fusion (RRF).
5. Re-rank candidates using a Cross-Encoder.
6. Consolidate adjacent chunks.
7. Build the final context.
8. Generate the answer using Ollama.

---

# PDF Processing

PDF parsing is performed using **Docling**.

Current implementation supports:

- Text extraction
- Table extraction
- Heading-aware chunking
- Metadata extraction

Current limitations:

- OCR disabled
- Image understanding disabled
- Optimized for born-digital PDFs

---

# API

## Ask Question

**POST**
**POST**

```
/ask
```

Example request

```json
{
  "question": "When should type 1 diabetes be suspected in adults?"
}
```

Example response

```json
{
  "answer": "...",
  "sources": [
    {
      "source": "...",
      "page": 12
    }
  ]
}
```

---

## Health Check

```
GET /health
```

---

## Readiness Check

```
GET /ready
```

---

# Configuration

Local development uses:

```
.env
```

Docker uses:

```
.env.docker
```

Important variables:

| Variable          | Description                      |
| ----------------- | -------------------------------- |
| QDRANT_HOST       | Qdrant host                      |
| QDRANT_PORT       | Qdrant port                      |
| QDRANT_COLLECTION | Collection name                  |
| OLLAMA_HOST       | Ollama server                    |
| EMBEDDING_MODEL   | Embedding model                  |
| RERANKER_MODEL    | Cross-Encoder model              |
| LLM_MODEL         | Ollama model                     |
| RETRIEVAL_LIMIT   | Initial retrieval count          |
| RERANK_TOP_K      | Number of reranked chunks        |
| RRF_K             | Reciprocal Rank Fusion parameter |

---

# Offline Support

Once the required models have been downloaded, the application can run completely offline.

Offline components include:

- Embedding model
- Cross-Encoder reranker
- Ollama model
- BM25 index
- Qdrant vector database

Example:

```bash
HF_HUB_OFFLINE=1 uv run -m src.evaluation.run
```

---

# Development Commands

## Ingestion

```bash
uv run --group ingest python -m src.core.ingestion.processor
```

## Retrieval Test

```bash
uv run python -m src.core.retrieval.test
```

## Evaluation

```bash
uv run -m src.evaluation.run
```

## API

```bash
uv run uvicorn src.api.main:app --reload
```

## Docker

```bash
docker compose up
```

---

# Evaluation

Evaluation scripts are available under:

```

```

src/evaluation/

````

Run evaluation:

```bash
uv run -m src.evaluation.run
````

---

## Future Improvements

- Streaming responses
- Metadata filtering
- Conversation memory
- Authentication
- CI/CD pipeline
- Cloud deployment
- Monitoring and metrics
- Improved table handling
- Better support for scanned PDFs

---

# Acknowledgements

This project makes use of the following open-source projects:

- Docling
- FastAPI
- Qdrant
- Sentence Transformers
- Hugging Face Transformers
- Ollama
- rank-bm25

---

# Repository

Repository:

```
https://github.com/adeeb018/medical-rag-assistant
```

Development branch:

```
dockerization-backend
```
