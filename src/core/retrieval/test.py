from src.core.generation import answer_question
from src.utils.logger import setup_logging

response = answer_question(
    question="When should type 1 diabetes be suspected in adults?",
)

print("\n")
print("=" * 100)
print("ANSWER")
print("=" * 100)
print(response["answer"])

print("\n")
print("=" * 100)
print("SOURCES")
print("=" * 100)

for source in response["retrieved"]:

    metadata = source["metadata"]

    print(
        f'Page {metadata["page"]} | {metadata["source"]}'
    )