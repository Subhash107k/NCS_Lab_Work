# Lab 01: Caesar Cipher

Python implementation and laboratory report for **Lab 01: Caesar Cipher**.

## Project Structure

```text
Lab_1/
├── caesar_cipher.py          # Python 3 implementation of the Caesar Cipher
├── caesar_Cipher.pdf         # Laboratory report (PDF)
└── README.md                 # Lab overview and usage guide
```

## Overview

- **Encryption:** $C = (P + K) \bmod 26$
- **Decryption:** $P = (C - K) \bmod 26$
- **Report:** [caesar_Cipher.pdf](caesar_Cipher.pdf)

## Running the Python Program

```powershell
cd Lab_1
python caesar_cipher.py
```

### Sample Output

```text
Enter the original message: Hello
Enter the secret key (shift value): 3

Original Message: Hello
Encrypted Message: Khoor
Decrypted Message: Hello
```
