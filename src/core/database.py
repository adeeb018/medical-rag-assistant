from qdrant_client import QdrantClient

client = QdrantClient(
    url="http://localhost:6333", 
    api_key="my_secret_api_key_@123"
)
