import logging

from src.core.generation.llm import get_ollama_client
from src.core.retrieval.bm25 import load_bm25
from src.core.retrieval.embed_query import get_model
from src.core.generation.reranker import get_reranker
from src.core.retrieval.dense import get_client

logger = logging.getLogger(__name__)


def initialize_resources():

    logger.info("Loading embedding model...")
    get_model()

    logger.info("Loading reranker...")
    get_reranker()

    logger.info("Connecting to Qdrant...")
    get_client()

    logger.info("Loading BM25 index...")
    load_bm25()

    logger.info("Connecting to Ollama...")
    get_ollama_client()

    logger.info("Application ready.")