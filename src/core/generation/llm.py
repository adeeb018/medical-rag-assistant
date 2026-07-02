from ollama import chat

from src.config import LLM_MODEL


def generate_answer(
    prompt: str,
) -> str:
    """
    Send prompt to Ollama.

    Parameters
    ----------
    prompt : str

    Returns
    -------
    str
    """

    response = chat(
        model=LLM_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    return response.message.content.strip()