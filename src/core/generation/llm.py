from ollama import chat

MODEL = "llama3.2:latest"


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
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    return response.message.content.strip()