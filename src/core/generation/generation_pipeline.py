from src.core.retrieval import retrieve

from .context_builder import build_context
from .prompt_builder import build_prompt
from .llm import generate_answer


def answer_question(
    question: str,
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

    results = retrieve(
        query=question,
        limit=limit,
    )

    context = build_context(results)

    prompt = build_prompt(
        question=question,
        context=context,
    )

    print(prompt)

    answer = generate_answer(prompt)

    return {
        "question": question,
        "answer": answer,
        "context": context,
        "sources": results,
    }