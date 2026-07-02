from src.config import RERANK_TOP_K, RETRIEVAL_LIMIT
from src.core.retrieval import retrieve
from src.core.generation.reranker import rerank
from src.core.generation.context_consolidator import consolidate_context
from src.core.generation.context_builder import build_context
from src.core.generation.prompt_builder import build_prompt
from src.core.generation.llm import generate_answer


class RAGService:
    """
    Orchestrates the complete RAG pipeline.
    """

    def ask(
        self,
        question: str,
        limit: int = RETRIEVAL_LIMIT,
    ) -> dict:
        """
        Execute the complete RAG pipeline.

        Parameters
        ----------
        question : str

        retrieved_chunks : list | None

        limit : int

        Returns
        -------
        dict
        """

        retrieved_chunks = retrieve(
                query=question,
                limit=limit,
        )

        reranked_chunks = rerank(
            query=question,
            chunks=retrieved_chunks,
            top_k=RERANK_TOP_K,
        )

        consolidated_chunks = consolidate_context(
            reranked_chunks,
        )

        context = build_context(
            consolidated_chunks,
        )

        prompt = build_prompt(
            question=question,
            context=context,
        )

        answer = generate_answer(
            prompt,
        )

        return {
            "question": question,
            "answer": answer,
            "context": context,
            "retrieved": retrieved_chunks,
            "reranked": reranked_chunks,
            "consolidated": consolidated_chunks,
        }