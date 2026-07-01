"""
Builds the final prompt sent to the LLM.
"""


def build_prompt(
    question: str,
    context: str,
) -> str:
    """
    Build the complete prompt for the LLM.

    Parameters
    ----------
    question : str
        User's question.

    context : str
        Retrieved context.

    Returns
    -------
    str
        Prompt ready to send to the LLM.
    """

    return f"""
You are an AI assistant that answers questions using medical guidelines.

Instructions:
- Answer the question directly in natural language.
- Answer ONLY using the provided context.
- Do NOT use outside medical knowledge.
- If the answer is not contained in the provided context, reply:
"I could not find this information in the provided medical guidelines."

- Do not guess.
- Do not fabricate information.
- If multiple excerpts contribute to the answer, combine them into one coherent response.
- Do not add conclusions or notes unless they are explicitly present in the provided context.

==================== CONTEXT ====================
{context}
==================== QUESTION ====================
{question}
==================== ANSWER ====================
""".strip()