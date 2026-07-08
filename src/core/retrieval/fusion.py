from collections import defaultdict

from src.config import RRF_K


def reciprocal_rank_fusion(
    dense_chunks: list,
    bm25_chunks: list,
    k: int = RRF_K,
):
    """
    Reciprocal Rank Fusion.

    Parameters
    ----------
    dense_chunks : list

    bm25_chunks : list

    k : int

    Returns
    -------
    list
    """

    fused_scores = defaultdict(float)
    chunk_lookup = {}

    for rank, chunk in enumerate(dense_chunks):

        key = (
            chunk["metadata"]["source"],
            chunk["metadata"]["page"],
            chunk["text"],
        )

        fused_scores[key] += 1 / (k + rank + 1)

        if key not in chunk_lookup:
            chunk_lookup[key] = chunk.copy()

        chunk_lookup[key]["dense_score"] = chunk["score"]

    for rank, chunk in enumerate(bm25_chunks):

        key = (
            chunk["metadata"]["source"],
            chunk["metadata"]["page"],
            chunk["text"],
        )

        fused_scores[key] += 1 / (k + rank + 1)

        if key not in chunk_lookup:
            chunk_lookup[key] = chunk.copy()

        chunk_lookup[key]["bm25_score"] = chunk["score"]

    fused = []

    for key, fusion_score in fused_scores.items():

        chunk = chunk_lookup[key]

        fused.append(
            {
                "score": fusion_score,          # Used by the rest of the pipeline
                "fusion_score": fusion_score,   # Explicit for debugging
                "dense_score": chunk.get("dense_score"),
                "bm25_score": chunk.get("bm25_score"),
                "text": chunk["text"],
                "metadata": chunk["metadata"],
            }
        )

    fused.sort(
        key=lambda chunk: chunk["score"],
        reverse=True,
    )

    return fused