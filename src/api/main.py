from fastapi import FastAPI
from src.api.routes import (
    ask_router,
    health_router,
)
from contextlib import asynccontextmanager
from .lifecycle import initialize_resources
from .exceptions import register_exception_handlers
from src.utils.logger import setup_logging

setup_logging()

@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_resources()
    yield

    # shutdown happens here later

app = FastAPI(
    title="Medical RAG Assistant",
    version="1.0.0",
    description="""
        Retrieve answers from medical guidelines using a hybrid RAG pipeline.
        Pipeline:
        - Dense Retrieval (Sentence Transformers)
        - BM25 Retrieval
        - Reciprocal Rank Fusion (RRF)
        - Cross-Encoder Re-ranking
        - Ollama LLM Generation
        """,
    lifespan=lifespan,
)

register_exception_handlers(app)

app.include_router(health_router)
app.include_router(ask_router)
