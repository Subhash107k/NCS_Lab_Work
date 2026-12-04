# Lab Report 01: Caesar Cipher (LaTeX Project)

University-standard LaTeX laboratory report template and complete source for **Cosmos College of Management and Technology** (Affiliated to Pokhara University), Department of ICT.

## Project Structure

```text
Lab_1/
├── assets/
│   └── college_logo.png      # College emblem used on the cover page
├── caesar_cipher.py          # Standalone Python 3 implementation
├── main.tex                  # Complete LaTeX source document
├── caesar_Cipher.pdf         # Compiled PDF report
└── README.md                 # Compilation and customization guide
```

## Running the Python Program

```powershell
cd Lab_1
python caesar_cipher.py
```

Sample interaction:

```text
Enter the original message: Hello
Enter the secret key (shift value): 3

Original Message: Hello
Encrypted Message: Khoor
Decrypted Message: Hello
```

## Editing Report Metadata

All institutional, student, and date fields are defined at the top of `main.tex` inside Section **1. Editable Document Metadata**:

```latex
\newcommand{\InstitutionName}{COSMOS COLLEGE OF MANAGEMENT AND TECHNOLOGY}
\newcommand{\Affiliation}{Affiliated to Pokhara University}
\newcommand{\CollegeLocation}{Sitapaila, Kathmandu}
\newcommand{\CollegeLogoPath}{assets/college_logo.png}

\newcommand{\ReportTitle}{LAB REPORT ON: Caesar Cipher}
\newcommand{\LabReportNumber}{01}

\newcommand{\StudentName}{Shubhash Kumar Thakur}
\newcommand{\StudentRollNo}{230334}
\newcommand{\StudentFaculty}{BE Computer}
\newcommand{\StudentGroup}{B}
\newcommand{\DepartmentName}{ICT}

\newcommand{\PracticalDate}{09/25/2026}
\newcommand{\SubmissionDate}{12/01/2026}
\newcommand{\SubmittedToInstructor}{} % Optional: add instructor name
```

Update any macro above and recompile—the cover page, running headers, and PDF metadata update automatically.

## Compilation Instructions

`main.tex` automatically detects the active LaTeX engine (`pdfLaTeX`, `XeLaTeX`, or `LuaLaTeX`) and selects Times New Roman-style typography without missing-font errors:

| Engine | Serif Font Used | Monospace Font Used |
| --- | --- | --- |
| **XeLaTeX / LuaLaTeX** (Windows / macOS) | Times New Roman | Consolas (or TeX Gyre Cursor) |
| **XeLaTeX / LuaLaTeX** (Overleaf / Linux) | TeX Gyre Termes (Times-compatible) | TeX Gyre Cursor (or Latin Modern Mono) |
| **pdfLaTeX** (Overleaf default) | `newtxtext` + `newtxmath` | `inconsolata` |

### Option 1: Compile on Overleaf (Recommended)

1. Compress the `Lab_1/` folder (containing `main.tex` and `assets/college_logo.png`) into a `.zip` archive, or upload the files directly into a new blank Overleaf project preserving the `assets/college_logo.png` path.
2. Set **Main document** to `main.tex` (Menu → Settings).
3. Click **Recompile**. It builds cleanly with Overleaf's default **pdfLaTeX** compiler, or you can switch **Compiler** to **XeLaTeX** or **LuaLaTeX** in the Overleaf menu.
4. Download the generated PDF from the toolbar.

### Option 2: Compile Locally (TeX Live / MiKTeX)

Open a terminal inside `Lab_1/` and run one of the following commands. Run twice so cross-references (`Table`, `Equation`, `Listing`) resolve cleanly.

**Using XeLaTeX (uses system Times New Roman on Windows/macOS):**
```bash
xelatex -jobname=caesar_Cipher main.tex
xelatex -jobname=caesar_Cipher main.tex
```

**Using LuaLaTeX:**
```bash
lualatex -jobname=caesar_Cipher main.tex
lualatex -jobname=caesar_Cipher main.tex
```

**Using pdfLaTeX:**
```bash
pdflatex -jobname=caesar_Cipher main.tex
pdflatex -jobname=caesar_Cipher main.tex
```

**Using `latexmk` (automatic multi-pass build):**
```bash
latexmk -xelatex -jobname=caesar_Cipher main.tex
# or
latexmk -pdf -jobname=caesar_Cipher main.tex
```

## Included Packages

All packages used in `main.tex` are part of standard Overleaf, TeX Live, and MiKTeX distributions:

`iftex`, `amsmath`, `amssymb` (XeLaTeX/LuaLaTeX), `fontspec` (XeLaTeX/LuaLaTeX), `newtxtext`/`newtxmath`/`inconsolata` (pdfLaTeX), `microtype`, `upquote`, `etoolbox`, `geometry`, `graphicx`, `xcolor`, `setspace`, `fancyhdr`, `titlesec`, `listings`, `array`, `booktabs`, `caption`, `float`, `enumitem`, `tcolorbox`, `hyperref`.
