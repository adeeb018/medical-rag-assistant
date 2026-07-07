from pathlib import Path
import os
from dotenv import load_dotenv

load_dotenv()


BASE_DIR = Path(__file__).resolve().parent.parent

DOCS_DIR = BASE_DIR / "data"
PDF_DIR = DOCS_DIR / "pdfs"
PARSED_DIR = DOCS_DIR / "parsed"
CHUNK_CACHE_DIR = DOCS_DIR / "chunks"
EMBEDDING_DIR = DOCS_DIR / "embeddings"
TABLE_CACHE_DIR = DOCS_DIR / "table_cache"
BM25_DIR = DOCS_DIR / "bm25"


# =============================================================================
# Qdrant
# =============================================================================

QDRANT_HOST = os.getenv(
    "QDRANT_HOST",
    "localhost",
)

QDRANT_PORT = int(
    os.getenv(
        "QDRANT_PORT",
        "6333",
    )
)

QDRANT_COLLECTION = os.getenv(
    "QDRANT_COLLECTION",
    "medical_documents",
)

QDRANT_API_KEY = os.getenv(
    "QDRANT_API_KEY",
    "",
)

# =============================================================================
# Models
# =============================================================================

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "BAAI/bge-small-en-v1.5",
)

RERANKER_MODEL = os.getenv(
    "RERANKER_MODEL",
    "BAAI/bge-reranker-base",
)

LLM_MODEL = os.getenv(
    "LLM_MODEL",
    "llama3.2:latest",
)

# =============================================================================
# Retrieval
# =============================================================================

RETRIEVAL_LIMIT = int(
    os.getenv(
        "RETRIEVAL_LIMIT",
        "20",
    )
)

RERANK_TOP_K = int(
    os.getenv(
        "RERANK_TOP_K",
        "8",
    )
)

RRF_K = int(
    os.getenv(
        "RRF_K",
        "60",
    )
)

# =============================================================================
# Ollama
# =============================================================================

OLLAMA_HOST = os.getenv(
    "OLLAMA_HOST",
    "http://localhost:11434",
)