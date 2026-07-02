from time import perf_counter

from fastapi import APIRouter
from ..schemas import (
    AskRequest,
    AskResponse,
    Source,
)
from src.core.rag import RAGService
import logging

logger = logging.getLogger(__name__)

router = APIRouter()
rag_service = RAGService()


@router.post(
    "/ask",
    response_model=AskResponse,
)
def ask(request: AskRequest):

    start = perf_counter()

    result = rag_service.ask(
        question=request.question,
    )

    sources = []
    seen = set()

    for chunk in result["consolidated"]:
        metadata = chunk["metadata"]
        key = (
            metadata["source"],
            metadata["page"],
            metadata["heading"],
        )

        if key in seen:
            continue

        seen.add(key)
        sources.append(
            Source(
                source=metadata["source"],
                page=metadata["page"],
                heading=metadata["heading"],
            )
        )
    total_time = perf_counter() - start
    logger.info(
        'Question="%s" answered in %.2f s',
        request.question,
        total_time,
    )

    return AskResponse(
        answer=result["answer"],
        sources=sources,
    )