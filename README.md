# 🧮 Scientific & Symbolic Calculator (Python – Web & Tkinter)

A **Scientific & Symbolic Calculator** powered by **Python 3** and **SymPy** (`calc_engine.py`), available both as:
1. A **Vercel Web App** (`public/index.html` + `api/calculate.py` serverless Python API), and
2. A **Desktop Tkinter GUI** (`Scientific_cali.py`).

---

## 📁 Project Structure

```text
Scientific-Calculator/
├── api/
│   └── calculate.py      # Vercel Python serverless endpoint (POST /api/calculate)
├── public/
│   └── index.html        # Dark-themed web calculator UI
├── calc_engine.py        # Shared math, coordinate & SymPy calculus engine
├── Scientific_cali.py    # Local Tkinter desktop GUI
├── test_calculator.py    # Unit tests (engine + API dispatch)
├── requirements.txt      # SymPy dependency for local & Vercel builds
└── vercel.json           # Vercel routing & function bundle configuration
```

---

## 📌 Features
- **Arithmetic & Safe AST Evaluator:** `+`, `−`, `×`, `÷`, `%`, `^`, implicit multiplication (`2π`, `2(3+4)`), `Enter` evaluate, `Esc` clear.
- **Trig & Hyperbolic:** Live **DEG / RAD** mode toggle, `sin`, `cos`, `tan`, `csc`, `sec`, `cot`, `asin`, `acos`, `atan`, `sinh`, `cosh`, `tanh`, plus `More` popup (`acsc`, `asec`, `acot`, `asinh`, `acosh`, `atanh`).
- **Powers, Logs & Coordinates:** `x²`, `x³`, `xʸ`, `√`, real `∛`, `x!`, `1/x`, `log`, `ln`, `eˣ`, `×10ⁿ`, `pol` / `rect` using `atan2`.
- **Symbolic Calculus (SymPy):** `D(x)` differentiation, `∫f(x)` indefinite integration, `∫ₐᵇ` definite integration (`expr, lower, upper`).

---

## ⚙️ Run Desktop GUI Locally

```bash
git clone https://github.com/tejasnaikj/Scientific-Calculator.git
cd Scientific-Calculator
pip install -r requirements.txt
python Scientific_cali.py
```

## 🚀 Deploy on Vercel

1. Import the `Scientific-Calculator` repository on Vercel (Framework Preset: **Other**).
2. Leave Build Command empty (Vercel serves `public/index.html` statically and deploys `api/calculate.py` with `requirements.txt` automatically).

## 🧪 Run Tests

```bash
python -m unittest test_calculator.py -v
```
