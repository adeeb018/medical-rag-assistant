from fastapi import APIRouter

from src.api.schemas import (
    AskRequest,
    AskResponse,
    Source,
)

from src.core.rag import RAGService


router = APIRouter()

rag_service = RAGService()


@router.post(
    "/ask",
    response_model=AskResponse,
)
def ask(
    request: AskRequest,
):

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

    return AskResponse(
        answer=result["answer"],
        sources=sources,
    )