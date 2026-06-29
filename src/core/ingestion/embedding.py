from pathlib import Path
import json

from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    VectorParams,
    PointStruct,
)

from sentence_transformers import SentenceTransformer

from src.config import EMBEDDING_DIR


COLLECTION_NAME = "medical_documents"
MAX_TOKENS = 512
BATCH_SIZE = 100


def create_embeddings(
    chunks,
):
    """
    Generate embeddings and upload them to Qdrant.

    Chunks larger than MAX_TOKENS are skipped and saved to:
        EMBEDDING_DIR/skipped_chunks.json

    Embedding statistics are saved to:
        EMBEDDING_DIR/embedding_stats.json
    """

    # Create output directory
    EMBEDDING_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    # Load embedding model
    model = SentenceTransformer(
        "BAAI/bge-small-en-v1.5"
    )

    tokenizer = model.tokenizer

    vector_size = (
        model.get_embedding_dimension()
    )

    # Connect to Qdrant
    qdrant = QdrantClient(
        url="http://localhost:6333",
        api_key="hi@123",
    )

    # Create collection if it doesn't exist
    existing_collections = {
        collection.name
        for collection in qdrant.get_collections().collections
    }

    if COLLECTION_NAME not in existing_collections:

        qdrant.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(
                size=vector_size,
                distance=Distance.COSINE,
            ),
        )

        print(
            f"Created collection: {COLLECTION_NAME}"
        )

    skipped_chunks = []
    points = []

    embedded_count = 0
    skipped_count = 0

    for idx, chunk in enumerate(chunks):

        

        # embedding_text = chunk["embedding_text"]
        original_text = chunk["text"]

        token_count = len(
            tokenizer.encode(original_text)
        )

        # Skip chunks exceeding model limit
        if token_count > MAX_TOKENS:

            skipped_chunks.append(
                {
                    "tokens": token_count,
                    # "embedding_text": embedding_text,
                    "text": original_text,
                    "metadata": chunk["metadata"],
                }
            )

            skipped_count += 1
            continue

        # Generate embedding
        embedding = model.encode(
            original_text,
            normalize_embeddings=True,
        ).tolist()

        # Create Qdrant point
        points.append(
            PointStruct(
                id=idx,
                vector=embedding,
                payload={
                    # "embedding_text": embedding_text,
                    "text": original_text,
                    **chunk["metadata"],
                },
            )
        )

        embedded_count += 1

        # Upload batch
        if len(points) >= BATCH_SIZE:

            qdrant.upsert(
                collection_name=COLLECTION_NAME,
                points=points,
            )

            print(
                f"Uploaded {len(points)} vectors"
            )

            points = []

    # Upload remaining vectors
    if points:

        qdrant.upsert(
            collection_name=COLLECTION_NAME,
            points=points,
        )

        print(
            f"Uploaded final {len(points)} vectors"
        )

    # Save skipped chunks
    skipped_file = (
        EMBEDDING_DIR
        / "skipped_chunks.json"
    )

    with open(
        skipped_file,
        "w",
        encoding="utf-8",
    ) as f:

        json.dump(
            skipped_chunks,
            f,
            ensure_ascii=False,
            indent=2,
        )

    # Save statistics
    stats = {
        "collection": COLLECTION_NAME,
        "embedding_model": "BAAI/bge-small-en-v1.5",
        "embedding_dimension": vector_size,
        "max_tokens": MAX_TOKENS,
        "embedded": embedded_count,
        "skipped": skipped_count,
        "total_chunks": len(chunks),
    }

    stats_file = (
        EMBEDDING_DIR
        / "embedding_stats.json"
    )

    with open(
        stats_file,
        "w",
        encoding="utf-8",
    ) as f:

        json.dump(
            stats,
            f,
            indent=2,
        )

    print("\nEmbedding Complete")
    print(
        f"Total Chunks : {len(chunks)}"
    )
    print(
        f"Embedded     : {embedded_count}"
    )
    print(
        f"Skipped      : {skipped_count}"
    )
    print(
        f"Collection   : {COLLECTION_NAME}"
    )
    print(
        f"Skipped File : {skipped_file}"
    )
    print(
        f"Stats File   : {stats_file}"
    )