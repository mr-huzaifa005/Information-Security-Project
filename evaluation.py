"""Evaluate Caesar cracking against labelled synthetic examples."""
from pathlib import Path
import csv
from analyzer import crack_caesar

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "cleaned_cipher_dataset.csv"
OUT = ROOT / "results" / "evaluation_results.csv"

def evaluate():
    with open(DATA, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    results = []
    checked = 0
    top1 = top3 = 0
    for row in rows:
        if row["cipher_type"] != "caesar":
            continue
        actual = int(row["key_or_shift"])
        ranked = crack_caesar(row["ciphertext"])
        shifts = [x["shift"] for x in ranked]
        rank = shifts.index(actual) + 1
        checked += 1
        top1 += rank == 1
        top3 += rank <= 3
        results.append({
            "record_id": row["record_id"],
            "actual_shift": actual,
            "predicted_shift": shifts[0],
            "true_shift_rank": rank,
            "top_1_correct": int(rank == 1),
            "top_3_correct": int(rank <= 3)
        })
    OUT.parent.mkdir(exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(results[0].keys()) if results else [])
        if results:
            writer.writeheader()
            writer.writerows(results)
    summary = {
        "caesar_cases": checked,
        "top_1_accuracy": top1 / checked if checked else 0.0,
        "top_3_accuracy": top3 / checked if checked else 0.0
    }
    print("Evaluation:", summary)
    print("Detailed results:", OUT)
    return summary

if __name__ == "__main__":
    evaluate()
