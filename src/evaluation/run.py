from time import perf_counter

from src.utils.helper import restart_ollama_model

from .dataset import load_dataset
from .evaluator import evaluate_question
from .metrics import retrieval_metrics
from .report import (
    create_report_folder,
    append_dataset_report,
    update_summary,
    save_summary,
)


dataset = load_dataset(
    "src/evaluation/questions/",
)

total_questions = len(dataset)

report_folder = create_report_folder(
    experiment="baseline",
)

summary = {}

overall_start = perf_counter()

DEBUG_QUESTION = (
    "When should type 1 diabetes be suspected in adults?"
)

for index, item in enumerate(dataset, start=1):

    # if DEBUG_QUESTION is not None:

    #     if item["question"] != DEBUG_QUESTION:

    #         continue

    if index % 10 == 0:
        print()
        print("Restarting Ollama model...")
        restart_ollama_model()
        print("Done.")
        
    print("=" * 80)
    print(f"Question : {index}/{total_questions}")
    print(f"Dataset  : {item['dataset']}")
    print(f"Remaining: {total_questions - index}")
    print(f"Question  : {item['question']}")
    print("=" * 80)

    question_start = perf_counter()

    result = evaluate_question(item)

    metrics = retrieval_metrics(
        expected=result["expected_sources"],
        chunks=result["retrieved"],
    )

    append_dataset_report(
        folder=report_folder,
        result=result,
        metrics=metrics,
    )

    update_summary(
        summary=summary,
        result=result,
        metrics=metrics,
    )

    question_time = perf_counter() - question_start
    elapsed_time = perf_counter() - overall_start

    average_time = elapsed_time / index
    remaining_time = average_time * (total_questions - index)

    print()
    print(f"Recall         : {metrics['recall']:.2%}")
    print(f"Precision      : {metrics['precision']:.2%}")
    print(f"Question Time  : {question_time:.2f} sec")
    print(f"Elapsed Time   : {elapsed_time:.2f} sec")
    print(f"Estimated Left : {remaining_time:.2f} sec")
    print()

save_summary(
    folder=report_folder,
    summary=summary,
)

total_time = perf_counter() - overall_start

print("=" * 80)
print("Evaluation Complete")
print("=" * 80)
print(f"Questions      : {total_questions}")
print(f"Total Time     : {total_time:.2f} sec")
print(f"Average / Ques : {total_time / total_questions:.2f} sec")
print(f"Reports        : {report_folder}")