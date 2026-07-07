# Medical RAG Assistant

A Retrieval-Augmented Generation (RAG) assistant that answers medical questions using NICE and WHO clinical guidelines. The system combines semantic search, keyword search, cross-encoder reranking, and a local Large Language Model (LLM) to generate grounded, context-aware responses.

---

## Features

- Hybrid retrieval using Dense Search and BM25
- Reciprocal Rank Fusion (RRF) for combining retrieval results
- Cross-Encoder reranking for improved relevance
- Sentence Transformers for embeddings
- Ollama for local LLM inference
- Qdrant vector database
- FastAPI REST API
- Dockerized deployment
- Offline inference support after model download

---

## Architecture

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
| Keyword Search     | BM25                   |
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

## Prerequisites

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

### 1. Start Qdrant

```bash
docker compose up qdrant
```

### 2. Start Ollama

```bash
ollama serve
```

Ensure the required model is installed:

```bash
ollama pull llama3.2
```

### 3. Run the FastAPI server

```bash
uv run uvicorn src.api.main:app --reload
```

The API will be available at:

```
http://localhost:8000
```

Swagger documentation:

```
http://localhost:8000/docs
```

---

## Running with Docker

Build and start all services:

```bash
docker compose up --build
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

If adding new medical guidelines:

1. Place PDF files inside:

```
data/pdfs/
```

2. Run the ingestion pipeline:

```bash
uv run -m src.core.ingestion.processor
```

The pipeline:

- Parses PDFs
- Creates chunks
- Generates embeddings
- Builds BM25 index
- Uploads vectors to Qdrant

---

## API

### Ask a Question

**POST**

```
/ask
```

Example request:

```json
{
  "question": "When should type 1 diabetes be suspected in adults?"
}
```

Example response:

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

## Configuration

### Local Development

Configuration is stored in:

```
.env
```

### Docker

Configuration is stored in:

```
.env.docker
```

Important variables:

| Variable          | Description          |
| ----------------- | -------------------- |
| QDRANT_HOST       | Qdrant server        |
| QDRANT_PORT       | Qdrant port          |
| QDRANT_COLLECTION | Collection name      |
| OLLAMA_HOST       | Ollama server        |
| EMBEDDING_MODEL   | Sentence Transformer |
| RERANKER_MODEL    | Cross Encoder        |
| LLM_MODEL         | Ollama model         |

---

## Retrieval Pipeline

The retrieval process consists of:

1. Embed the user query.
2. Perform dense retrieval using Qdrant.
3. Perform BM25 keyword retrieval.
4. Merge rankings using Reciprocal Rank Fusion.
5. Re-rank candidates using a Cross-Encoder.
6. Build the final context.
7. Generate the answer using Ollama.

---

## Evaluation

Evaluation scripts are available under:

```
src/evaluation/
```

Run evaluation:

```bash
uv run -m src.evaluation.run
```

---

## Future Improvements

- Streaming responses
- Metadata filtering
- Conversation memory
- Authentication
- CI/CD pipeline
- Cloud deployment
- Monitoring and metrics

---

## License

This project is licensed under the MIT License.
