
import json

# Load correct answers
with open("ground_truth.json", "r") as file:
    ground_truth = json.load(file)

# Load Gemini extracted results from extracted_data folder
with open("extracted_data/extracted_results.json", "r") as file:
    extracted_results = json.load(file)


# Evaluation counters
correct = 0
incorrect = 0
missing = 0
total = 0


# Compare each extracted claim
for claim_id, correct_data in ground_truth.items():

    if claim_id not in extracted_results:
        print(f"\n{claim_id}: Not extracted (API error)")
        continue

    extracted_data = extracted_results[claim_id]

    print(f"\nEvaluating {claim_id}:")

    for field, correct_value in correct_data.items():

        total += 1
        extracted_value = extracted_data.get(field)

        if extracted_value == correct_value:
            correct += 1
            print(f"{field}: CORRECT")

        elif extracted_value is None:
            missing += 1
            print(f"{field}: MISSING")

        else:
            incorrect += 1
            print(f"{field}: INCORRECT")


# Calculate accuracy
accuracy = (correct / total) * 100 if total > 0 else 0


# Final report
print("\n" + "=" * 40)
print("CLAIM EXTRACTION EVALUATION REPORT")
print("=" * 40)

print("Total fields evaluated:", total)
print("Correct fields:", correct)
print("Incorrect fields:", incorrect)
print("Missing fields:", missing)
print("Claims not extracted:", len(ground_truth) - len(extracted_results))
print("Accuracy:", round(accuracy, 2), "%")

print("\nEvaluation completed!")
