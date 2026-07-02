from sentence_transformers import CrossEncoder

from src.config import RERANKER_MODEL

_reranker = None

def get_reranker():
    global _reranker

    if _reranker is None:
        _reranker = CrossEncoder(
            RERANKER_MODEL,
            trust_remote_code=True,
        )

    return _reranker


def rerank(query: str, chunks: list, top_k: int = 10):
    """
    Rerank retrieved chunks using a cross-encoder.

    Args:
        query: User question.
        chunks: List returned by retrieve().
        top_k: Number of chunks to keep.

    Returns:
        Reranked list of chunks.
    """

    if not chunks:
        return []

    pairs = [
        (query, chunk["text"])
        for chunk in chunks
    ]

    reranker = get_reranker()

    scores = reranker.predict(pairs)

    for chunk, score in zip(chunks, scores):
        chunk["rerank_score"] = float(score)

    chunks.sort(
        key=lambda x: x["rerank_score"],
        reverse=True,
    )

    return chunks[:top_k]