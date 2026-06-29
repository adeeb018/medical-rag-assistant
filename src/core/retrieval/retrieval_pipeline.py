from .search import search_qdrant


def retrieve(
    query: str,
    limit: int = 10,
):

    results = search_qdrant(
        query=query,
        limit=limit,
    )

    retrieved_chunks = []

    for hit in results:

        payload = hit.payload

        retrieved_chunks.append(
            {
                "score": hit.score,
                "text": payload.get(
                    "text",
                    "",
                ),
                # "embedding_text": payload.get(
                #     "embedding_text",
                #     "",
                #     ),
                "metadata": {
                    key: value
                    for key, value in payload.items()
                    if key not in {
                        "text",
                        # "embedding_text",
                    }
                },
            }
        )

    return retrieved_chunks