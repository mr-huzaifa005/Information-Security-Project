"""Classical cipher encryption and decryption functions."""

def caesar_encrypt(text: str, shift: int) -> str:
    result = []
    shift %= 26
    for char in text:
        if char.isalpha() and char.isascii():
            base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return ''.join(result)


def caesar_decrypt(text: str, shift: int) -> str:
    return caesar_encrypt(text, -shift)


def vigenere_encrypt(text: str, key: str) -> str:
    key_letters = [c.lower() for c in key if c.isalpha() and c.isascii()]
    if not key_letters:
        raise ValueError("Vigenere key must contain at least one English letter.")
    out, j = [], 0
    for char in text:
        if char.isalpha() and char.isascii():
            base = ord('A') if char.isupper() else ord('a')
            shift = ord(key_letters[j % len(key_letters)]) - ord('a')
            out.append(chr((ord(char) - base + shift) % 26 + base))
            j += 1
        else:
            out.append(char)
    return ''.join(out)


def vigenere_decrypt(text: str, key: str) -> str:
    key_letters = [c.lower() for c in key if c.isalpha() and c.isascii()]
    if not key_letters:
        raise ValueError("Vigenere key must contain at least one English letter.")
    out, j = [], 0
    for char in text:
        if char.isalpha() and char.isascii():
            base = ord('A') if char.isupper() else ord('a')
            shift = ord(key_letters[j % len(key_letters)]) - ord('a')
            out.append(chr((ord(char) - base - shift) % 26 + base))
            j += 1
        else:
            out.append(char)
    return ''.join(out)
