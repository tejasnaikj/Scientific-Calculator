# Scientific & Symbolic Calculator (Python — Web & Desktop)

A dual-interface **Scientific & Symbolic Calculator** powered by a shared **Python 3** and **SymPy** core ([`calc_engine.py`](calc_engine.py)), deployed both as a **Vercel serverless web app** and as a **Tkinter desktop application**.

**Live Demo:** [scientific-calculator-pi-azure.vercel.app](https://scientific-calculator-pi-azure.vercel.app/)

---

## Architecture

A single computation engine drives both interfaces so numeric, coordinate, and symbolic calculus behavior stays identical everywhere:

```text
Web UI (public/index.html) ── POST /api/calculate ──► api/calculate.py (Vercel Python Handler)
                                                               │
                                                               ▼
Desktop GUI (Scientific_cali.py, Tkinter) ──────────► calc_engine.py (AST Evaluator + SymPy)
```

---

## Features

- **Safe AST Expression Evaluator:**
  Parses and evaluates arithmetic expressions via Python's `ast` module with a strict function/constant whitelist (no raw `eval()`), automatic symbol normalization (`×`, `÷`, `−`, `π`, `√`, `^`), and implicit multiplication (`2π`, `2(3+4)`).
- **Trigonometry & Hyperbolics (`DEG` / `RAD`):**
  Live **DEG / RAD** toggle supporting `sin`, `cos`, `tan`, `csc`/`cosec`, `sec`, `cot`, inverse trig (`asin`, `acos`, `atan`, `acsc`/`acosec`, `asec`, `acot`), and hyperbolic functions (`sinh`, `cosh`, `tanh`, `asinh`, `acosh`, `atanh`) with domain validation.
- **Powers, Roots, Logarithms & Combinatorics:**
  `x²`, `x³`, `xʸ`, `√`, real negative-preserving cube root (`cbrt(-8) = -2`), `x!` (non-negative integers up to `1000`), `1/x`, `log` (base 10), `ln`, `eˣ`, and `×10ⁿ`.
- **Polar ↔ Rectangular Coordinate Conversions:**
  Quadrant-accurate `rect_to_polar` (`x, y` → `r ∠ θ°`) using `math.atan2` and `polar_to_rect` (`r, θ°` → `x ± yi`).
- **Symbolic Calculus (`SymPy`):**
  - **Differentiation:** `d/dx` (`differentiate_expr`)
  - **Indefinite Integration:** `∫ f(x) dx` (`integrate_expr`)
  - **Definite Integration:** `expr, lower, upper` (`definite_integrate_expr`, falling back to `sympy.N` when no closed-form antiderivative exists)
  - Supports calculator aliases such as `cosec(x)` and `ln(x)`.

---

## API Reference (`POST /api/calculate`)

`api/calculate.py` exposes both static fallback HTML (`GET /`), a health check (`GET /api`), and JSON dispatch (`POST /api/calculate`, max payload `16384` bytes):

```json
{
  "action": "eval | unary | polar | rect | diff | integrate | def_integrate",
  "expr": "x^2, 0, 3",
  "op": "sin",
  "degMode": true
}
```

Successful responses return HTTP `200` with `{"result": "...", "history": "..."}`.

---

## Project Structure

```text
Scientific-Calculator/
├── api/
│   └── calculate.py      # Vercel Python serverless handler (GET /, GET /api, POST /api/calculate)
├── public/
│   └── index.html        # Dark-themed web calculator frontend
├── calc_engine.py        # Shared AST math evaluator, coordinate converters & SymPy engine
├── Scientific_cali.py    # Tkinter desktop GUI application
├── test_calculator.py    # Unit tests covering engine logic, security & API dispatch
├── pyproject.toml        # Project metadata (Python >=3.12) & Vercel entrypoint config
├── requirements.txt      # SymPy runtime dependency (sympy>=1.13)
└── README.md
```

---

## Local Setup

### Prerequisites

- **Python 3.12+** (with `tkinter` installed for the desktop GUI)

### Install & Run Desktop GUI

```bash
git clone https://github.com/tejasnaikj/Scientific-Calculator.git
cd Scientific-Calculator
pip install -r requirements.txt
python Scientific_cali.py
```

### Run Unit Tests

```bash
python -m unittest test_calculator.py -v
```

`test_calculator.py` verifies implicit multiplication, `DEG`/`RAD` trig, real negative cube roots, factorial bounds, injection protection against arbitrary Python expressions, quadrant-aware polar conversions, SymPy calculus, and `handle_calculation()` API serialization.

---

## Deployment (Vercel)

1. Import the `Scientific-Calculator` repository in [Vercel](https://vercel.com/) with Framework Preset **Other**.
2. Keep the Build Command empty—[`pyproject.toml`](pyproject.toml) points Vercel to `api.calculate:handler`, `public/index.html` is served statically, and `requirements.txt` installs `sympy>=1.13`.
