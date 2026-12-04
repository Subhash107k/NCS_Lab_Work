# NCS_Lab_Work

A collection of hands-on **Network and Cyber Security** laboratory exercises covering networking fundamentals, network configuration, security concepts, cryptography, ethical hacking, and practical cybersecurity techniques using industry-relevant tools.

## Academic Information

| Field | Details |
| --- | --- |
| **Institution** | Cosmos College of Management and Technology *(Affiliated to Pokhara University)* |
| **Location** | Sitapaila, Kathmandu |
| **Department** | ICT |
| **Faculty / Group** | BE Computer — Group B |
| **Student** | Shubhash Kumar Thakur (Roll No.: `230334`) |

## Laboratory Index

| Lab | Topic | Implementation | Report | Practical Date | Submission Date |
| :---: | --- | --- | --- | :---: | :---: |
| [Lab 01](Lab_1/) | Caesar Cipher (Encryption & Decryption) | [caesar_cipher.py](Lab_1/caesar_cipher.py) | [LaTeX](Lab_1/main.tex) · [PDF](Lab_1/caesar_Cipher.pdf) · [Guide](Lab_1/README.md) | 09/25/2026 | 12/01/2026 |

## Repository Structure

```text
NCS_Lab_Work/
├── Lab_1/
│   ├── assets/
│   │   └── college_logo.png   # College logo used on the report cover page
│   ├── caesar_cipher.py       # Python 3 implementation of the Caesar Cipher
│   ├── main.tex               # Complete LaTeX laboratory report source
│   ├── caesar_Cipher.pdf      # Compiled laboratory report (PDF)
│   └── README.md              # Lab 01 execution and compilation guide
├── .gitignore                 # Ignores LaTeX auxiliary files, Python caches, and OS clutter
├── LICENSE                    # Repository license
└── README.md                  # Main repository overview
```

## Quick Start

### Run a Python Lab Script
```powershell
cd Lab_1
python caesar_cipher.py
```

### Compile a LaTeX Lab Report Locally
Ensure **MiKTeX** or **TeX Live** is installed, then run `xelatex` twice inside the lab directory so equations, tables, and listing references resolve cleanly:

```powershell
cd Lab_1
xelatex -jobname=caesar_Cipher main.tex
xelatex -jobname=caesar_Cipher main.tex
```

You can also upload any lab directory to Overleaf and click **Recompile** (`pdfLaTeX`, `XeLaTeX`, and `LuaLaTeX` are all supported).

## License

This repository is licensed under the terms in [LICENSE](LICENSE).
