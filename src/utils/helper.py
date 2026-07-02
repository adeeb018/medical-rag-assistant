import subprocess

from src.config import LLM_MODEL


def restart_ollama_model():

    subprocess.run(
        [
            "ollama",
            "stop",
            LLM_MODEL,
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )