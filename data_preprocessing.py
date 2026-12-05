"""Prepare a synthetic ciphertext dataset for repeatable project experiments."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "data" / "synthetic_cipher_dataset.csv"
OUTPUT = ROOT / "cleaned_cipher_dataset.csv"

def load_and_clean_data(source=SOURCE, output=OUTPUT):
    rows = []
    with open(source, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            plaintext = row["plaintext"].strip()
            ciphertext = row["ciphertext"].strip()
            if plaintext and ciphertext:
                rows.append({
                    "record_id": row["record_id"],
                    "cipher_type": row["cipher_type"].strip().lower(),
                    "plaintext": plaintext,
                    "ciphertext": ciphertext,
                    "key_or_shift": row["key_or_shift"].strip()
                })
    with open(output, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["record_id","cipher_type","plaintext","ciphertext","key_or_shift"])
        writer.writeheader()
        writer.writerows(rows)
    return rows

if __name__ == "__main__":
    cleaned = load_and_clean_data()
    print(f"Prepared {len(cleaned)} records -> {OUTPUT.name}")
