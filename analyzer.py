"""Frequency analysis and Caesar cipher cracking using chi-squared scoring."""
import string

ENGLISH_FREQ = {
    'a': 0.08167, 'b': 0.01492, 'c': 0.02782, 'd': 0.04253,
    'e': 0.12702, 'f': 0.02228, 'g': 0.02015, 'h': 0.06094,
    'i': 0.06966, 'j': 0.00153, 'k': 0.00772, 'l': 0.04025,
    'm': 0.02406, 'n': 0.06749, 'o': 0.07507, 'p': 0.01929,
    'q': 0.00095, 'r': 0.05987, 's': 0.06327, 't': 0.09056,
    'u': 0.02758, 'v': 0.00978, 'w': 0.02360, 'x': 0.00150,
    'y': 0.01974, 'z': 0.00074
}

def letter_frequencies(text: str) -> dict:
    letters = [c.lower() for c in text if c.isalpha() and c.isascii()]
    total = len(letters)
    if total == 0:
        return {letter: 0.0 for letter in string.ascii_lowercase}
    return {letter: letters.count(letter) / total for letter in string.ascii_lowercase}


def chi_squared_score(text: str) -> float:
    letters = [c.lower() for c in text if c.isalpha() and c.isascii()]
    total = len(letters)
    if total == 0:
        return float("inf")
    score = 0.0
    for letter in string.ascii_lowercase:
        observed = letters.count(letter)
        expected = total * ENGLISH_FREQ[letter]
        score += ((observed - expected) ** 2) / expected
    return score


def crack_caesar(ciphertext: str) -> list:
    candidates = []
    for shift in range(26):
        from ciphers import caesar_decrypt
        plaintext = caesar_decrypt(ciphertext, shift)
        candidates.append({
            "shift": shift,
            "plaintext": plaintext,
            "score": chi_squared_score(plaintext)
        })
    return sorted(candidates, key=lambda item: item["score"])
