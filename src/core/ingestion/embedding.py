from pathlib import Path
import json

from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    VectorParams,
    PointStruct,
)

from sentence_transformers import SentenceTransformer

from src.config import EMBEDDING_DIR, EMBEDDING_MODEL, QDRANT_API_KEY, QDRANT_COLLECTION, QDRANT_HOST, QDRANT_PORT

import logging

logger = logging.getLogger(__name__)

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
        EMBEDDING_MODEL,
    )

    tokenizer = model.tokenizer

    vector_size = (
        model.get_embedding_dimension()
    )

    # Connect to Qdrant
    qdrant = QdrantClient(
        url=f"http://{QDRANT_HOST}:{QDRANT_PORT}",
        api_key=QDRANT_API_KEY,
    )

    # Create collection if it doesn't exist
    existing_collections = {
        collection.name
        for collection in qdrant.get_collections().collections
    }

    if QDRANT_COLLECTION not in existing_collections:

        qdrant.create_collection(
            collection_name=QDRANT_COLLECTION,
            vectors_config=VectorParams(
                size=vector_size,
                distance=Distance.COSINE,
            ),
        )

        logger.info("Created Qdrant collection: %s", QDRANT_COLLECTION)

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
                collection_name=QDRANT_COLLECTION,
                points=points,
            )

            logger.info("Uploaded %d vectors", len(points))

            points = []

    # Upload remaining vectors
    if points:

        qdrant.upsert(
            collection_name=QDRANT_COLLECTION,
            points=points,
        )

        logger.info("Uploaded final %d vectors", len(points))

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
        "collection": QDRANT_COLLECTION,
        "embedding_model": EMBEDDING_MODEL,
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

    logger.info(
        "Embedding complete. Total=%d, Embedded=%d, Skipped=%d, Collection=%s",
        len(chunks),
        embedded_count,
        skipped_count,
        QDRANT_COLLECTION,
    )

    logger.info("Skipped chunks saved to %s", skipped_file)
    logger.info("Embedding statistics saved to %s", stats_file)