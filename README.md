# TS-Helper — Control Systems Analysis Tool

Automated solver for Control Systems Theory (Teoria Sistemelor). Parses MATLAB-style system definitions and produces complete step-by-step mathematical solutions with LaTeX formulas and interactive plots.

Supports both a **CLI** (Markdown report output) and a **web GUI** (React frontend + FastAPI backend).

## Features

- **MATLAB parser** — `tf()`, `ss()`, `zpk()`, `conv()`, `feedback()`, `series()`, `parallel()`
- **Three input modes** (GUI):
  - MATLAB `tf()` syntax
  - Differential equation (ODE) with automatic Laplace transform conversion
  - Block diagram / feedback system definition
- **9 automated analyses**, each with full derivation steps:
  - Poles-zeros with stability classification and operating regime
  - Routh-Hurwitz stability (including special and parametric cases)
  - Step, impulse, and ramp response (partial fractions + inverse Laplace)
  - Steady-state error (system type, error constants)
  - Time-domain performance (damping ratio, natural frequency, overshoot, settling time)
  - Frequency analysis (Bode, Nyquist, stability margins)
  - Root locus (asymptotes, breakaway points, imaginary axis crossings)
  - State-space (controllability, observability, canonical forms FCC/FCO)
  - TF to SS conversions
- **Interactive Plotly.js graphs** with zoom, pan, and hover tooltips
- **Dark mode** with system preference detection and manual toggle
- **Animated UI** with staggered fade-in and slide transitions
- **Markdown report** output (CLI) with LaTeX formulas compatible with Obsidian

## Architecture

```
TS-Helper/
  main.py                  # CLI entry point
  input_template.m         # Documented MATLAB input template
  backend/
    server.py              # FastAPI REST API (port 8000)
    models.py              # Pydantic DTOs for API responses
  frontend/                # React + TypeScript + Vite (port 5173)
  ts_helper/
    parser/                # MATLAB file parser + AST nodes
    models/                # System class (TF/SS/ZPK), connections
    analysis/              # All 9 analysis modules
    output/                # Markdown generator, LaTeX utils, plot data
    utils/                 # Validators, error types
  output/                  # Default CLI output directory
```

## Requirements

- Python 3.10+
- Node.js 18+ (for the frontend)

### Python dependencies

```
sympy, numpy, scipy, matplotlib, control, pandas, fastapi, uvicorn, pydantic
```

Install with:

```bash
pip install -r requirements.txt
```

## Usage

### Web GUI (recommended)

Start the backend:

```bash
cd TS-Helper
python backend/server.py
```

Start the frontend (in a separate terminal):

```bash
cd TS-Helper/frontend
npm install
npm run dev
```

Open `http://localhost:5173` in your browser.

### CLI

```bash
python main.py input_file.m [-o output_directory]
```

| Argument | Description | Default |
|----------|-------------|---------|
| `input_file` | Path to the `.m` file | (required) |
| `-o`, `--output` | Output directory | `output/` |

The CLI generates:
- `Rezolvare_Exercitiu.md` — full report with all derivations
- `*.png` — plots (step response, Bode, Nyquist, root locus, pole-zero map)

### Input examples

**MATLAB tf() syntax:**

```matlab
H = tf([2 1], [1 5 6]);
```

**Differential equation (GUI only):**

```
y'' + 5y' + 6y = 2u' + u
```

**Block diagram (GUI only):**

```
K = tf([1 6], [1 4])
G = tf([2], [1 3 0])
feedback: negative
forward: K, G
```

## Performance

All analyses complete within 2 seconds regardless of system order. Systems of order 3+ use numerical residue decomposition (scipy) for inverse Laplace transforms, while order 1-2 systems use full symbolic computation (sympy).

## License

Academic project — Control Systems Theory (Teoria Sistemelor si Control Automat).
