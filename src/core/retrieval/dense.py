from qdrant_client import QdrantClient

from src.config import QDRANT_API_KEY, QDRANT_COLLECTION, QDRANT_HOST, QDRANT_PORT

from .embed_query import embed_query

client = QdrantClient(
    url=f"http://{QDRANT_HOST}:{QDRANT_PORT}",
    api_key=QDRANT_API_KEY,
)

def get_client():
    client.get_collections()
    return client


def search_dense(
    query: str,
    limit: int = 10,
):

    query_vector = embed_query(query)

    response = client.query_points(
        collection_name=QDRANT_COLLECTION,
        query=query_vector,
        limit=limit,
        with_payload=True,
    )

    return response.points