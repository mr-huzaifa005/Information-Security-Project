"""Convenience loader for the prepared CSV dataset."""
import csv
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "cleaned_cipher_dataset.csv"

def load_dataset(path=DATA_FILE):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

if __name__ == "__main__":
    records = load_dataset()
    print(f"Loaded {len(records)} prepared records.")
    for row in records[:3]:
        print(row)
