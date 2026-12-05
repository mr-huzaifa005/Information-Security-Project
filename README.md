# Classical Cipher Analyzer and Cracker
**Course:** CS-507 Information Security  
**Group:** 11

## Group Members
- Muhammad Umer Farooq — 2024-UAM-4624
- Hammad Saleem — 2024-UAM-4621
- Muhammad Huziafa — 2024-UAM-4608

## Project Overview
This educational prototype demonstrates classical cipher operations and basic cryptanalysis:
- Caesar cipher encryption and decryption.
- Vigenere cipher encryption and decryption when the key is known.
- Letter-frequency analysis.
- Caesar cipher candidate ranking using a chi-squared English-frequency score.
- Evaluation on a labelled synthetic dataset.

**Current limitation:** automatic Vigenere key recovery is not implemented. Caesar cracking is less reliable on very short ciphertexts. Results from the included synthetic dataset should not be treated as universal accuracy.

## Repository Structure
```text
Classical_Cipher_Analyzer_Group11/
├── app.py
├── ciphers.py
├── analyzer.py
├── data_preprocessing.py
├── load_and_prepare_data.py
├── evaluation.py
├── requirements.txt
├── README.md
├── data/
│   └── synthetic_cipher_dataset.csv
├── cleaned_cipher_dataset.csv
├── results/
│   └── evaluation_results.csv
└── tests/
    └── test_project.py
```

## Setup
Python 3.10 or newer is recommended.

```bash
python -m venv .venv
```
Windows:
```bash
.venv\Scripts\activate
```
Install dependencies:
```bash
pip install -r requirements.txt
```

## Run the Dashboard
```bash
streamlit run app.py
```

## Prepare Data and Run Evaluation
```bash
python data_preprocessing.py
python load_and_prepare_data.py
python evaluation.py
```

## Run Tests
```bash
python -m unittest discover -s tests -v
```

## Method Summary
For Caesar cipher, each English alphabet letter is shifted by a fixed key from 0 to 25. The cracker tries all 26 possible shifts and ranks resulting plaintext candidates by chi-squared distance from standard English letter frequencies. Lower scores indicate a closer match to the reference frequency profile.

## Dataset and Ethics
The included dataset is synthetic and created for academic testing. It contains no real personal, university, or organizational information.

## GitHub Submission Checklist
- Create the repository under the group's authorized GitHub account.
- Upload this complete folder.
- Add the instructor as collaborator using the instructor's GitHub username/email supplied by the instructor.
- Commit actual work regularly; do not fabricate commit dates or contributions.
- Complete `CONTRIBUTIONS.md` with each member's real tasks and dates.
- Ensure every group member can explain the code and results in the viva.

## AI Assistance Disclosure
AI tools may have been used to assist with code drafting, debugging, test preparation, and documentation organization. The group must review, run, understand, and verify all submitted work and disclose AI assistance according to course instructions.
