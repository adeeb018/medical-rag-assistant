import pickle

from src.config import BM25_DIR, RETRIEVAL_LIMIT
import logging

logger = logging.getLogger(__name__)

from .tokenizer import tokenize


INDEX_FILE = BM25_DIR / "bm25.pkl"
CHUNKS_FILE = BM25_DIR / "chunks.pkl"

bm25 = None
chunks = None

def load_bm25():
    global bm25, chunks

    if bm25 is not None:
        return
    logger.info("Loading BM25 index...")

    with open(INDEX_FILE, "rb") as f:
        bm25 = pickle.load(f)

    with open(CHUNKS_FILE, "rb") as f:
        chunks = pickle.load(f)
    
    logger.info(
        "Loaded BM25 index with %d chunks.",
        len(chunks),
    )


def search_bm25(
    query: str,
    limit: int = RETRIEVAL_LIMIT,
):
    """
    Search BM25 index.

    Parameters
    ----------
    query : str

    limit : int

    Returns
    -------
    list[dict]
    """

    load_bm25()

    query_tokens = tokenize(query)

    scores = bm25.get_scores(query_tokens)

    ranked = sorted(
        enumerate(scores),
        key=lambda item: item[1],
        reverse=True,
    )[:limit]

    results = []

    for index, score in ranked:

        chunk = chunks[index]

        results.append(
            {
                "score": float(score),
                "text": chunk["text"],
                "metadata": chunk["metadata"],
            }
        )

    return results