from qdrant_client import QdrantClient

from .embed_query import embed_query


COLLECTION_NAME = "medical_documents"
QDRANT_API_KEY = "hi@123"


def get_qdrant_client():

    return QdrantClient(
        url="http://localhost:6333",
        api_key="hi@123",
    )


def search_qdrant(
    query: str,
    limit: int = 10,
):

    client = get_qdrant_client()

    query_vector = embed_query(query)

    response = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=limit,
        with_payload=True,
    )

    return response.points