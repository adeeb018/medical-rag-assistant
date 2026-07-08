from sentence_transformers import SentenceTransformer

from src.config import EMBEDDING_MODEL

_model = None


def get_model():
    global _model

    if _model is None:
        _model = SentenceTransformer(
            EMBEDDING_MODEL
        )

    return _model


def embed_query(
    query: str,
) -> list[float]:

    model = get_model()

    embedding = model.encode(
        query,
        normalize_embeddings=True,
    )

    return embedding.tolist()