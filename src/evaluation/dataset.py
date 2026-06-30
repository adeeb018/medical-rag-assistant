import json


from pathlib import Path
import json


def load_dataset(folder: str):

    questions = []

    for file in Path(folder).glob("*.json"):

        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)

        for question in data:

            question["dataset"] = file.stem

            questions.append(question)

    return questions