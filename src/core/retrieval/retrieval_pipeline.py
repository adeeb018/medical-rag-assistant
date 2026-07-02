from src.config import RETRIEVAL_LIMIT

from .fusion import reciprocal_rank_fusion
from .bm25 import search_bm25
from .dense import search_dense

def _convert_dense_results(points):

    chunks = []

    for point in points:
        payload = point.payload
        chunks.append(
            {
                "score": float(point.score),
                "text": payload.get(
                    "text",
                    "",
                ),
                "metadata": {
                    key: value
                    for key, value in payload.items()
                    if key != "text"
                },
            }
        )
    return chunks


def retrieve(
    query: str,
    limit: int = RETRIEVAL_LIMIT,
):
    # search dense gives us points, we need to convert them to chunks
    dense_points = search_dense(
        query=query,
        limit=limit,
    )

    dense_chunks = _convert_dense_results(
        dense_points,
    )

    bm25 = search_bm25(
        query=query,
        limit=limit,
    )

    return reciprocal_rank_fusion(
        dense_chunks=dense_chunks,
        bm25_chunks=bm25,
    )[:limit]