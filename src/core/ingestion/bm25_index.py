import pickle

from rank_bm25 import BM25Okapi
from src.core.retrieval.tokenizer import tokenize

from src.config import BM25_DIR
import logging

logger = logging.getLogger(__name__)


BM25_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

INDEX_FILE = BM25_DIR / "bm25.pkl"
CHUNKS_FILE = BM25_DIR / "chunks.pkl"


def build_bm25_index(chunks: list[dict]):
    """
    Build BM25 index and save it to disk.

    Parameters
    ----------
    chunks : list[dict]
        Processed chunks after enrichment.
    """
    
    logger.info(f"bm25 chunk info : {chunks[0]}")
    if not chunks:
        raise ValueError(
            "No chunks provided for BM25 indexing."
        )

    logger.info("=" * 80)
    logger.info("Building BM25 Index")
    logger.info("=" * 80)

    corpus = [
        tokenize(chunk["text"])
        for chunk in chunks
    ]

    bm25 = BM25Okapi(corpus)

    with open(
        INDEX_FILE,
        "wb",
    ) as f:

        pickle.dump(
            bm25,
            f,
        )

    # Keep only the data required during retrieval
    retrieval_chunks = [
        {
            "text": chunk["text"],
            "metadata": chunk["metadata"],
        }
        for chunk in chunks
    ]

    with open(
        CHUNKS_FILE,
        "wb",
    ) as f:

        pickle.dump(
            retrieval_chunks,
            f,
        )

    logger.info(
        "BM25 index built successfully."
    )
    logger.info(
        f"Documents indexed : {len(chunks)}"
    )
    logger.info(
        f"Index saved to     : {INDEX_FILE}"
    )
    logger.info(
        f"Chunks saved to    : {CHUNKS_FILE}"
    )