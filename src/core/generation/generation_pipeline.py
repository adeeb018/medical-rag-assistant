# from .context_consolidator import consolidate_context

# from .reranker import rerank
# from src.core.retrieval import retrieve

# from .context_builder import build_context
# from .prompt_builder import build_prompt
# from .llm import generate_answer


# def answer_question(
#     question: str,
#     limit: int = 20,
# ):
#     """
#     Complete RAG pipeline.

#     Parameters
#     ----------
#     question : str

#     limit : int

#     Returns
#     -------
#     dict
#     """
    
#     retrieved_chunks = retrieve(
#             query=question,
#             limit=limit,
#     )

#     reranked_chunks = rerank(
#         query=question,
#         chunks=retrieved_chunks,
#         top_k=8,
#     )

#     consolidated_chunks = consolidate_context(
#         reranked_chunks,
#     )

#     context = build_context(consolidated_chunks)

#     prompt = build_prompt(
#         question=question,
#         context=context,
#     )

#     # print(prompt)

#     answer = generate_answer(prompt)

#     return {
#         "question": question,
#         "answer": answer,
#         "context": context,
#         "retrieved": retrieved_chunks,
#         "reranked": reranked_chunks,
#         "consolidated": consolidated_chunks,
#     }


from src.config import RETRIEVAL_LIMIT


def answer_question(
    question: str,
    limit: int = RETRIEVAL_LIMIT,
):
    
    from src.core.rag import RAGService

    _service = RAGService()
    
    return _service.ask(
        question=question,
        limit=limit,
    )