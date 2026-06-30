import subprocess


def restart_ollama_model():

    subprocess.run(
        [
            "ollama",
            "stop",
            "llama3.2:latest",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )