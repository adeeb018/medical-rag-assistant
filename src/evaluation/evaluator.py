from src.core.retrieval import retrieve
from src.core.generation import answer_question


def evaluate_question(question_data):

    question = question_data["question"]

    retrieved = retrieve(
        query=question,
        limit=20,
    )

    result = answer_question(
        question,
        retrieved_chunks=retrieved,
    )

    return {
        "dataset": question_data["dataset"],
        "question": question,
        "expected_sources": question_data["expected_sources"],
        "retrieved": result["retrieved"],
        "reranked": result["reranked"],
        "answer": result["answer"],
        "context": result["context"],
    }