from qdrant_client import QdrantClient

from .embed_query import embed_query


COLLECTION_NAME = "medical_documents"
QDRANT_API_KEY = "hi@123"

client = QdrantClient(
    url="http://localhost:6333",
    api_key=QDRANT_API_KEY,
)



def search_dense(
    query: str,
    limit: int = 10,
):

    query_vector = embed_query(query)

    response = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=limit,
        with_payload=True,
    )

    return response.points