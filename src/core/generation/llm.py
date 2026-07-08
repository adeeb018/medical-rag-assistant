from ollama import Client

from src.config import (LLM_MODEL, OLLAMA_HOST)

_client = None

def get_ollama_client():
    global _client
    if _client is None:
        _client = Client(
            host=OLLAMA_HOST,
        )
        _client.ps()
    return _client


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
    client = get_ollama_client()

    response = client.chat(
        model=LLM_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    return response.message.content.strip()