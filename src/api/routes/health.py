from fastapi import APIRouter, HTTPException

from src.core.retrieval.bm25 import load_bm25
from src.core.retrieval.dense import get_client

router = APIRouter()


@router.get("/health")
def health():

    return {
        "status": "healthy",
    }


@router.get("/ready")
def ready():
    try:
        get_client().get_collections()
        load_bm25()

        return {
            "status": "ready",
        }
    except Exception as e:
        raise HTTPException(
            status_code=503,
            detail=str(e),
        )