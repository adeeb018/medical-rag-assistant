from src.core.generation import answer_question


response = answer_question(
    question="what are the guildliness for treating asthma",
)

# print("\n")
# print("=" * 100)
# print("ANSWER")
# print("=" * 100)
# print(response["answer"])

# print("\n")
# print("=" * 100)
# print("SOURCES")
# print("=" * 100)

# for source in response["sources"]:

#     metadata = source["metadata"]

#     print(
#         f'Page {metadata["page"]} | {metadata["heading"]}'
#     )