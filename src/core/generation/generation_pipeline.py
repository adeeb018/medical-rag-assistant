from .reranker import rerank
from src.core.retrieval import retrieve

from .context_builder import build_context
from .prompt_builder import build_prompt
from .llm import generate_answer


def answer_question(
    question: str,
    retrieved_chunks=None,
    limit: int = 20,
):
    """
    Complete RAG pipeline.

    Parameters
    ----------
    question : str

    limit : int

    Returns
    -------
    dict
    """

    if retrieved_chunks is None:
        retrieved_chunks = retrieve(
            query=question,
            limit=limit,
        )

    reranked_chunks = rerank(
        query=question,
        chunks=retrieved_chunks,
        top_k=8,
    )

    context = build_context(reranked_chunks)

    prompt = build_prompt(
        question=question,
        context=context,
    )

    # print(prompt)

    answer = generate_answer(prompt)

    return {
        "question": question,
        "answer": answer,
        "context": context,
        "retrieved": retrieved_chunks,
        "reranked": reranked_chunks,
    }