# Caesar & Vigenere Cipher Tool

A Python implementation of two classical substitution ciphers with a brute-force cracker and frequency analysis. 

## Features

- Caesar cipher — encrypt, decrypt, and brute-force crack
- Vigenere cipher — encrypt and decrypt with a keyword
- Letter frequency analysis (foundation of cryptanalysis)
- Interactive menu that works in both Jupyter and terminal
- Auto-demo when imported into a notebook

## Requirements

- Python 3.6 or higher
- No external libraries — standard library only

## Usage

### In Jupyter Notebook

```python
import cipher_tool  # prints demo automatically
```

Then call any function directly:

```python
# Caesar
cipher_tool.caesar_encrypt("Hello World", shift=13)   # → 'Uryyb Jbeyq'
cipher_tool.caesar_decrypt("Uryyb Jbeyq", shift=13)   # → 'Hello World'
cipher_tool.caesar_brute_force("Khoor")               # try all 25 shifts

# Vigenere
cipher_tool.vigenere_encrypt("Attack at dawn", "SECRET")
cipher_tool.vigenere_decrypt("Sxvrgp eh Hsap", "SECRET")

# Frequency analysis
cipher_tool.show_frequency("your ciphertext here")

# Interactive menu
cipher_tool.menu()
```

### In terminal

```bash
python cipher_tool.py
```

## Example output

```
================================================
CAESAR CIPHER DEMO
================================================
  Original  : Hello Sage
  Encrypted : Khoor Vdjh (shift=3)
  Decrypted : Hello Sage

================================================
VIGENERE CIPHER DEMO
================================================
  Original  : Attack at dawn
  Keyword   : SECRET
  Encrypted : Sxvrgp eh Hsap
  Decrypted : Attack at dawn
```

## Cryptography concepts demonstrated

| Concept | Where |
|---------|-------|
| Substitution cipher | Caesar and Vigenere encryption |
| Modular arithmetic | `(ord(ch) - base + shift) % 26` |
| Brute-force attack | `caesar_brute_force()` — tries all 25 shifts |
| Frequency analysis | `show_frequency()` — basis of classical cryptanalysis |
| Polyalphabetic cipher | Vigenere uses a different shift per character |

## Why these ciphers matter for IT security

Caesar and Vigenere are broken by modern standards — but understanding *why* they fail (brute-force, frequency analysis) is the foundation for understanding why modern ciphers like AES are designed the way they are.

## Project structure

```
cipher-tool/
├── cipher_tool.py    # Main script
└── README.md         # This file
```

## Skills demonstrated

- Python: functions, string/ASCII manipulation, loops, input validation
- Cryptography: substitution ciphers, polyalphabetic ciphers, cryptanalysis basics
- Clean code: modular design, docstrings, reusable functions

