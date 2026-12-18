
import json
from pathlib import Path


# Find project root
BASE_DIR = Path(__file__).resolve().parent.parent

# Load correct answers
with open(BASE_DIR / "ground_truth.json", "r") as file:
    ground_truth = json.load(file)


def evaluate_claim(claim_id, extracted_data):

    if claim_id not in ground_truth:
        return {
            "error": "No correct answer found for this claim."
        }

    correct_data = ground_truth[claim_id]

    correct = 0
    incorrect = 0
    missing = 0
    review_queue = []

    field_results = {}

    for field, correct_value in correct_data.items():

        extracted_value = extracted_data.get(field)

        if extracted_value == correct_value:
            correct += 1
            status = "CORRECT"

        elif extracted_value is None:
            missing += 1
            status = "MISSING"
            review_queue.append(field)

        else:
            incorrect += 1
            status = "INCORRECT"
            review_queue.append(field)

        field_results[field] = {
            "extracted": extracted_value,
            "expected": correct_value,
            "status": status
        }

    total = correct + incorrect + missing

    accuracy = (correct / total) * 100 if total else 0

    return {
        "claim_id": claim_id,
        "total_fields": total,
        "correct": correct,
        "incorrect": incorrect,
        "missing": missing,
        "accuracy": round(accuracy, 2),
        "field_results": field_results,
        "human_review_required": len(review_queue) > 0,
        "review_queue": review_queue
    }


# Run evaluation on existing batch results
def evaluate_all():

    results_path = BASE_DIR / "extracted_data" / "extracted_results.json"

    with open(results_path, "r") as file:
        extracted_results = json.load(file)

    correct = 0
    incorrect = 0
    missing = 0
    total = 0

    for claim_id, extracted_data in extracted_results.items():

        result = evaluate_claim(claim_id, extracted_data)

        if "error" in result:
            continue

        print(f"\nEvaluating {claim_id}:")

        for field, details in result["field_results"].items():
            print(field, ":", details["status"])

        correct += result["correct"]
        incorrect += result["incorrect"]
        missing += result["missing"]
        total += result["total_fields"]

    accuracy = (correct / total) * 100 if total else 0

    print("\n" + "=" * 40)
    print("CLAIM EXTRACTION EVALUATION REPORT")
    print("=" * 40)

    print("Total fields evaluated:", total)
    print("Correct fields:", correct)
    print("Incorrect fields:", incorrect)
    print("Missing fields:", missing)
    print("Accuracy:", round(accuracy, 2), "%")

    print("\nEvaluation completed!")


if __name__ == "__main__":
    evaluate_all()
