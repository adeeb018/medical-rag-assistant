from qdrant_client import QdrantClient
from src.config import QDRANT_HOST, QDRANT_PORT

client = QdrantClient(
    url=f"http://{QDRANT_HOST}:{QDRANT_PORT}",
    api_key="my_secret_api_key_@123"
)
