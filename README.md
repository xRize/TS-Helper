# TS_Helper — Rezolvare Automată Teoria Sistemelor

Aplicație Python care parsează fișiere MATLAB (`.m`) cu definiții de sisteme de control și generează **automat** rezolvări academice complete în format Markdown, cu derivări pas cu pas în LaTeX și grafice.

## Funcționalități

- **Parser MATLAB** — suportă `tf()`, `ss()`, `zpk()`, `conv()`, `feedback()`, `series()`, `parallel()`
- **Analiză automată completă** — definești doar sistemul, aplicația rulează toate analizele aplicabile:
  - Poli-zerouri cu clasificare stabilitate externă (BIBO) și regim de funcționare
  - Stabilitate Routh-Hurwitz (inclusiv cazuri speciale și parametrice)
  - Răspuns la treaptă, impuls, rampă (descompunere fracții parțiale + Laplace inversă)
  - Eroare staționară (tip sistem, constante de eroare, erori la treaptă/rampă/parabolă)
  - Performanțe temporale (ζ, ωn, suprareglaj, timp de stabilizare)
  - Analiză în frecvență (Bode, Nyquist, margini de stabilitate)
  - Locul rădăcinilor (asimptote, puncte de desprindere, intersecții axa jω)
  - Controlabilitate, observabilitate, forme canonice FCC/FCO, minimalitate
  - Conversii TF ↔ SS
- **Clasificare regim**: aperiodic amortizat, amortizat critic, oscilant amortizat, oscilant neamortizat (periodic), instabil
- **Raport Markdown** cu formule LaTeX compatibile Obsidian
- **Grafice matplotlib** (PNG, 300 DPI)

## Instalare

### Cerințe
- Python 3.10+
- pip

### Pași

```bash
# Clonare sau descărcare proiect
cd TS_Helper

# Creare mediu virtual (recomandat)
python -m venv venv
source venv/bin/activate   # Linux/macOS
# sau: venv\Scripts\activate  # Windows

# Instalare dependențe
pip install -r requirements.txt
```

### Dependențe
- `sympy` — calcul simbolic
- `numpy`, `scipy` — calcul numeric
- `matplotlib` — generare grafice
- `control` — diagrame Bode/Nyquist/Root Locus
- `pandas` — utilitar date

## Utilizare

### 1. Creează un fișier `.m` cu definițiile sistemelor

```matlab
% Exemplu simplu: funcție de transfer
H = tf([2 1], [1 5 6]);

% Sistem instabil
Hdes = tf([1], [1 4 -5]);

% Sistem în spațiul stărilor
A = [0 1; -2 -3];
B = [0; 1];
C = [1 0];
D = 0;
sys = ss(A, B, C, D);
```

> **Nu trebuie să apelezi comenzi de analiză** (`step`, `bode`, etc.) — aplicația le rulează automat pe toate sistemele definite.

### 2. Rulează aplicația

```bash
python main.py fisier_input.m
```

### Opțiuni

```bash
python main.py fisier_input.m -o director_output
```

| Argument | Descriere | Implicit |
|----------|-----------|----------|
| `input_file` | Calea către fișierul `.m` | (obligatoriu) |
| `-o`, `--output` | Directorul de ieșire | `output/` |

### 3. Rezultate

Aplicația generează în directorul de ieșire:
- `Rezolvare_Exercitiu.md` — raportul complet cu toate derivările
- `*.png` — graficele (răspuns treaptă, Bode, Nyquist, Root Locus, hartă poli-zerouri etc.)

## Structura raportului generat

```
---
title: Rezolvare Exercițiu — Teoria Sistemelor
tags: [TS, rezolvare]
date: ...
---

# Date de intrare
# Obiectivele analizei
# Pași de rezolvare
  (pentru fiecare sistem: toate analizele cu derivări complete)
# Verificări și observații
# Grafice
# Concluzii
```

## Template de intrare

Fișierul `input_template.m` conține exemple documentate pentru toate tipurile de definiții suportate. Poate fi folosit ca punct de plecare.

## Structura proiectului

```
main.py                     # Punct de intrare
input_template.m            # Template documentat
ts_helper/
  parser/
    matlab_parser.py        # Parser fișiere .m
    ast_nodes.py            # Tipuri de noduri AST
  models/
    system.py               # Clasa System (TF/SS/ZPK)
    connections.py           # series, parallel, feedback
  analysis/
    poles_zeros.py           # Poli-zerouri + clasificare regim
    stability.py             # Routh-Hurwitz
    time_response.py         # Răspuns treaptă/impuls/rampă
    steady_state_error.py    # Eroare staționară
    performance.py           # Performanțe temporale
    frequency.py             # Bode, Nyquist, margini
    root_locus.py            # Locul rădăcinilor
    state_space.py           # Controlabilitate, observabilitate, FCC/FCO
  output/
    markdown_gen.py          # Generator raport Markdown
    latex_utils.py           # Formatare LaTeX
    plot_gen.py              # Generator grafice matplotlib
  utils/
    validators.py            # Verificări precondții
    errors.py                # Excepții cu mesaje în română
output/                      # Directorul implicit pentru rezultate
docs/                        # Materiale de referință MATLAB
```

## Exemple

```bash
# Rulare cu template-ul inclus
python main.py input_template.m

# Rulare cu un fișier din docs/
python main.py docs/test3pb1.m -o output_test

# Rezultatul se deschide cu orice editor Markdown (recomandat: Obsidian)
```

## Licență

Proiect academic — Teoria Sistemelor și Control Automat.
