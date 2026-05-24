"""
Caesar & Vigenere Cipher Tool
==============================
GitHub : https://github.com/avoidtalks

Encrypt and decrypt messages using two classical substitution ciphers.
Runs perfectly in Jupyter Notebook or any Python 3 environment.

Concepts demonstrated:
  - String manipulation and ASCII arithmetic
  - Functions with clear inputs/outputs
  - Classical cryptography fundamentals
  - Input validation
"""


#Caesar Cipher

def caesar_encrypt(text: str, shift: int) -> str:
    """Shift every letter forward by `shift` positions. Non-letters unchanged."""
    shift = shift % 26
    result = []
    for ch in text:
        if ch.isupper():
            result.append(chr((ord(ch) - ord('A') + shift) % 26 + ord('A')))
        elif ch.islower():
            result.append(chr((ord(ch) - ord('a') + shift) % 26 + ord('a')))
        else:
            result.append(ch)
    return "".join(result)


def caesar_decrypt(text: str, shift: int) -> str:
    """Reverse a Caesar encryption by shifting backwards."""
    return caesar_encrypt(text, -shift)


def caesar_brute_force(ciphertext: str) -> None:
    """Print all 25 possible Caesar decryptions — useful for cracking."""
    print("Brute-force Caesar decryption:")
    print("-" * 40)
    for shift in range(1, 26):
        attempt = caesar_decrypt(ciphertext, shift)
        print(f"  Shift {shift:2d}: {attempt}")


#Vigenere Cipher

def _vigenere(text: str, keyword: str, encrypt: bool) -> str:
    """Core Vigenere logic shared by encrypt and decrypt."""
    keyword = keyword.upper()
    if not keyword.isalpha():
        raise ValueError("Keyword must contain letters only.")

    result = []
    key_index = 0

    for ch in text:
        if ch.isalpha():
            shift = ord(keyword[key_index % len(keyword)]) - ord('A')
            if not encrypt:
                shift = -shift
            if ch.isupper():
                result.append(chr((ord(ch) - ord('A') + shift) % 26 + ord('A')))
            else:
                result.append(chr((ord(ch) - ord('a') + shift) % 26 + ord('a')))
            key_index += 1
        else:
            result.append(ch)

    return "".join(result)


def vigenere_encrypt(text: str, keyword: str) -> str:
    """Encrypt text using the Vigenere cipher with the given keyword."""
    return _vigenere(text, keyword, encrypt=True)


def vigenere_decrypt(text: str, keyword: str) -> str:
    """Decrypt a Vigenere-encrypted message using the same keyword."""
    return _vigenere(text, keyword, encrypt=False)


#Analysis Helper

def letter_frequency(text: str) -> dict:
    """
    Count letter frequency in text (case-insensitive).
    Useful for frequency analysis — a technique to crack substitution ciphers.
    """
    freq = {}
    for ch in text.lower():
        if ch.isalpha():
            freq[ch] = freq.get(ch, 0) + 1
    return dict(sorted(freq.items(), key=lambda x: x[1], reverse=True))


def show_frequency(text: str) -> None:
    """Print a simple letter frequency bar chart."""
    freq = letter_frequency(text)
    total = sum(freq.values()) or 1
    print("Letter frequency analysis:")
    print("-" * 40)
    for letter, count in list(freq.items())[:10]:
        bar = "#" * int(count / total * 40)
        print(f"  {letter.upper()}  {bar} {count}")


#Interactive Menu

def menu() -> None:
    """Simple interactive menu — works in Jupyter and terminal."""
    print("\n" + "=" * 48)
    print("    CIPHER TOOL — Sweta Koirala")
    print("=" * 48)
    print("  1. Caesar  — encrypt")
    print("  2. Caesar  — decrypt")
    print("  3. Caesar  — brute force (crack)")
    print("  4. Vigenere — encrypt")
    print("  5. Vigenere — decrypt")
    print("  6. Frequency analysis")
    print("  0. Quit")
    print("-" * 48)

    choice = input("Choose an option: ").strip()

    if choice == "0":
        print("Goodbye!")
        return

    text = input("Enter text: ")

    if choice == "1":
        shift = int(input("Shift (1-25): "))
        print("\nEncrypted:", caesar_encrypt(text, shift))

    elif choice == "2":
        shift = int(input("Shift (1-25): "))
        print("\nDecrypted:", caesar_decrypt(text, shift))

    elif choice == "3":
        caesar_brute_force(text)

    elif choice == "4":
        keyword = input("Keyword: ")
        print("\nEncrypted:", vigenere_encrypt(text, keyword))

    elif choice == "5":
        keyword = input("Keyword: ")
        print("\nDecrypted:", vigenere_decrypt(text, keyword))

    elif choice == "6":
        show_frequency(text)

    else:
        print("Invalid option.")

    again = input("\nRun again? (y/n): ").strip().lower()
    if again == "y":
        menu()


#Quick demo (runs on import in Jupyter)

def demo() -> None:
    """Demonstrate both ciphers with a sample message."""
    print("=" * 48)
    print("CAESAR CIPHER DEMO")
    print("=" * 48)
    msg = "Hello Sweta"
    shift = 3
    enc = caesar_encrypt(msg, shift)
    dec = caesar_decrypt(enc, shift)
    print(f"  Original  : {msg}")
    print(f"  Encrypted : {enc}  (shift={shift})")
    print(f"  Decrypted : {dec}")

    print()
    print("=" * 48)
    print("VIGENERE CIPHER DEMO")
    print("=" * 48)
    msg2 = "Attack at dawn"
    key = "SECRET"
    enc2 = vigenere_encrypt(msg2, key)
    dec2 = vigenere_decrypt(enc2, key)
    print(f"  Original  : {msg2}")
    print(f"  Keyword   : {key}")
    print(f"  Encrypted : {enc2}")
    print(f"  Decrypted : {dec2}")

    print()
    print("=" * 48)
    print("FREQUENCY ANALYSIS")
    print("=" * 48)
    show_frequency("The quick brown fox jumps over the lazy dog")


#Entry point

if __name__ == "__main__":
    # Running as a script → interactive menu
    menu()
else:
    # Imported in Jupyter → show demo automatically
    demo()
    print("\nFunctions ready: caesar_encrypt, caesar_decrypt, caesar_brute_force,")
    print("                 vigenere_encrypt, vigenere_decrypt, show_frequency, menu()")
