from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DOCS_DIR = BASE_DIR / "data"
PDF_DIR = DOCS_DIR / "pdfs"
PARSED_DIR = DOCS_DIR / "parsed"
CHUNK_CACHE_DIR = DOCS_DIR / "chunks"
EMBEDDING_DIR = DOCS_DIR / "embeddings"
TABLE_CACHE_DIR = DOCS_DIR / "table_cache"
BM25_DIR = DOCS_DIR / "bm25"
