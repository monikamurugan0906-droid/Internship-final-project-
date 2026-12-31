# evaluate.py - simple human-review evaluation sheet
import csv

test_cases = [
    {
        "question": "What is RAG?",
        "reference": "RAG retrieves relevant information and uses it as context."
    },
    {
        "question": "Why use a structured prompt?",
        "reference": "It makes instructions and expected output clearer."
    }
]

# Add the actual model output after running your application.
rows = []
for case in test_cases:
    rows.append({
        "question": case["question"],
        "reference_answer": case["reference"],
        "model_answer": "",
        "relevance_score_1_to_5": "",
        "groundedness_score_1_to_5": "",
        "human_review_notes": "Enter review notes"
    })

with open("evaluation_results.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print("Evaluation template saved: evaluation_results.csv")
