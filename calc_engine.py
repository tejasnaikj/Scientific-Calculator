"""Core numeric, coordinate, and symbolic calculus engine for Scientific Calculator."""

from __future__ import annotations

import ast
import math
import re
from typing import Callable

import sympy as sp
from sympy.parsing.sympy_parser import (
    convert_xor,
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)

_SYMPY_TRANSFORMS = standard_transformations + (
    implicit_multiplication_application,
    convert_xor,
)

_TOKEN_RE = re.compile(
    r"(\d+(?:\.\d+)?|[A-Za-z_][A-Za-z0-9_]*|[()+\-*/%,]|\s+)"
)


def _cbrt(x: float) -> float:
    """Compute real cube root, preserving negative sign for negative inputs."""
    if x < 0:
        return -((-x) ** (1.0 / 3.0))
    return x ** (1.0 / 3.0)


def _factorial(x: float) -> int:
    """Compute factorial for non-negative integers within safe bounds."""
    if not float(x).is_integer() or x < 0:
        raise ValueError("Factorial requires a non-negative integer")
    n = int(x)
    if n > 1000:
        raise ValueError("Factorial input too large (max 1000)")
    return math.factorial(n)


def format_number(value: float | int) -> str:
    """Format numeric results cleanly without floating-point dust or trailing .0."""
    if isinstance(value, bool):
        raise ValueError("Invalid numeric value")
    num = float(value)
    if math.isnan(num) or math.isinf(num):
        raise ValueError("Result is undefined or infinite")
    if abs(num) < 1e-12:
        num = 0.0
    rounded = round(num, 12)
    if rounded.is_integer() and abs(rounded) < 1e15:
        return str(int(rounded))
    text = f"{rounded:.12g}"
    return text


def _insert_implicit_multiplication(expr: str) -> str:
    """Normalize display symbols and insert missing '*' for implicit multiplication."""
    cleaned = (
        expr.strip()
        .replace("×", "*")
        .replace("÷", "/")
        .replace("−", "-")
        .replace("π", "pi")
        .replace("√", "sqrt")
        .replace("^", "**")
    )
    if not cleaned:
        raise ValueError("Empty expression")

    # Preserve ** before tokenizing by temporarily substituting a marker
    cleaned = cleaned.replace("**", " __POW__ ")
    raw_tokens = [t for t in _TOKEN_RE.findall(cleaned) if not t.isspace()]
    tokens: list[str] = []
    for t in raw_tokens:
        if t == "__POW__":
            tokens.append("**")
        else:
            tokens.append(t)

    func_names = {
        "sin",
        "cos",
        "tan",
        "csc",
        "cosec",
        "sec",
        "cot",
        "asin",
        "acos",
        "atan",
        "acsc",
        "acosec",
        "asec",
        "acot",
        "sinh",
        "cosh",
        "tanh",
        "asinh",
        "acosh",
        "atanh",
        "sqrt",
        "cbrt",
        "log",
        "log10",
        "ln",
        "exp",
        "abs",
        "fact",
        "factorial",
    }

    def is_number(tok: str) -> bool:
        return bool(re.fullmatch(r"\d+(?:\.\d+)?", tok))

    def is_ident(tok: str) -> bool:
        return bool(re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", tok))

    out: list[str] = []
    for idx, tok in enumerate(tokens):
        if idx > 0:
            prev = tokens[idx - 1]
            prev_is_val = is_number(prev) or prev == ")" or (is_ident(prev) and prev not in func_names)
            curr_is_val = is_number(tok) or tok == "(" or is_ident(tok)
            if prev_is_val and curr_is_val:
                if not (is_ident(prev) and prev in func_names and tok == "("):
                    out.append("*")
        out.append(tok)

    return "".join(out)


def _build_env(deg_mode: bool) -> dict[str, object]:
    """Build whitelisted constants and functions for AST evaluation."""
    to_rad = math.radians if deg_mode else (lambda v: v)
    from_rad = math.degrees if deg_mode else (lambda v: v)

    def safe_tan(x: float) -> float:
        r = to_rad(x)
        if abs(math.cos(r)) < 1e-12:
            raise ValueError("Tangent undefined at this angle")
        return math.tan(r)

    def safe_csc(x: float) -> float:
        s = math.sin(to_rad(x))
        if abs(s) < 1e-12:
            raise ValueError("Cosecant undefined at this angle")
        return 1.0 / s

    def safe_sec(x: float) -> float:
        c = math.cos(to_rad(x))
        if abs(c) < 1e-12:
            raise ValueError("Secant undefined at this angle")
        return 1.0 / c

    def safe_cot(x: float) -> float:
        s = math.sin(to_rad(x))
        if abs(s) < 1e-12:
            raise ValueError("Cotangent undefined at this angle")
        return math.cos(to_rad(x)) / s

    def safe_acsc(x: float) -> float:
        if abs(x) < 1:
            raise ValueError("acsc domain requires |x| >= 1")
        return from_rad(math.asin(1.0 / x))

    def safe_asec(x: float) -> float:
        if abs(x) < 1:
            raise ValueError("asec domain requires |x| >= 1")
        return from_rad(math.acos(1.0 / x))

    def safe_acot(x: float) -> float:
        if x == 0:
            return from_rad(math.pi / 2)
        return from_rad(math.atan(1.0 / x))

    return {
        "pi": math.pi,
        "e": math.e,
        "sin": lambda x: math.sin(to_rad(x)),
        "cos": lambda x: math.cos(to_rad(x)),
        "tan": safe_tan,
        "csc": safe_csc,
        "cosec": safe_csc,
        "sec": safe_sec,
        "cot": safe_cot,
        "asin": lambda x: from_rad(math.asin(x)),
        "acos": lambda x: from_rad(math.acos(x)),
        "atan": lambda x: from_rad(math.atan(x)),
        "acsc": safe_acsc,
        "acosec": safe_acsc,
        "asec": safe_asec,
        "acot": safe_acot,
        "sinh": math.sinh,
        "cosh": math.cosh,
        "tanh": math.tanh,
        "asinh": math.asinh,
        "acosh": math.acosh,
        "atanh": math.atanh,
        "sqrt": math.sqrt,
        "cbrt": _cbrt,
        "log": math.log10,
        "log10": math.log10,
        "ln": math.log,
        "exp": math.exp,
        "abs": abs,
        "fact": _factorial,
        "factorial": _factorial,
    }


_BIN_OPS: dict[type[ast.operator], Callable[[float, float], float]] = {
    ast.Add: lambda a, b: a + b,
    ast.Sub: lambda a, b: a - b,
    ast.Mult: lambda a, b: a * b,
    ast.Div: lambda a, b: a / b,
    ast.Mod: lambda a, b: a % b,
    ast.Pow: lambda a, b: a**b,
}

_UNARY_OPS: dict[type[ast.unaryop], Callable[[float], float]] = {
    ast.UAdd: lambda a: +a,
    ast.USub: lambda a: -a,
}


def _eval_ast(node: ast.AST, env: dict[str, object]) -> float:
    if isinstance(node, ast.Expression):
        return _eval_ast(node.body, env)
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            return float(node.value)
        raise ValueError("Invalid literal in expression")
    if isinstance(node, ast.Name):
        if node.id in env and isinstance(env[node.id], (int, float)):
            return float(env[node.id])  # type: ignore[arg-type]
        raise ValueError(f"Unknown symbol: {node.id}")
    if isinstance(node, ast.UnaryOp):
        op_fn = _UNARY_OPS.get(type(node.op))
        if op_fn is None:
            raise ValueError("Unsupported unary operation")
        return op_fn(_eval_ast(node.operand, env))
    if isinstance(node, ast.BinOp):
        op_fn = _BIN_OPS.get(type(node.op))
        if op_fn is None:
            raise ValueError("Unsupported operator")
        left = _eval_ast(node.left, env)
        right = _eval_ast(node.right, env)
        if isinstance(node.op, (ast.Div, ast.Mod)) and right == 0:
            raise ValueError("Division by zero")
        if isinstance(node.op, ast.Pow) and abs(right) > 10000:
            raise ValueError("Exponent too large")
        result = op_fn(left, right)
        if isinstance(result, complex):
            raise ValueError("Complex result in real evaluation")
        return float(result)
    if isinstance(node, ast.Call):
        if not isinstance(node.func, ast.Name) or node.keywords:
            raise ValueError("Unsupported function call")
        fn = env.get(node.func.id)
        if not callable(fn):
            raise ValueError(f"Unknown function: {node.func.id}")
        args = [_eval_ast(arg, env) for arg in node.args]
        try:
            res = fn(*args)
        except ZeroDivisionError as exc:
            raise ValueError("Division by zero") from exc
        except (ValueError, OverflowError) as exc:
            raise ValueError(str(exc) or "Math domain error") from exc
        if isinstance(res, complex):
            raise ValueError("Complex result in real evaluation")
        return float(res)
    raise ValueError("Invalid syntax")


def evaluate_expression(expr: str, deg_mode: bool = False) -> float:
    """Safely evaluate a mathematical expression string without raw eval()."""
    normalized = _insert_implicit_multiplication(expr)
    try:
        tree = ast.parse(normalized, mode="eval")
    except SyntaxError as exc:
        raise ValueError("Invalid expression syntax") from exc
    env = _build_env(deg_mode)
    result = _eval_ast(tree, env)
    if math.isnan(result) or math.isinf(result):
        raise ValueError("Result is undefined or infinite")
    return result


def apply_unary(op: str, expr: str, deg_mode: bool = False) -> str:
    """Evaluate the current entry and apply a unary scientific operation."""
    val = evaluate_expression(expr, deg_mode=deg_mode)
    env = _build_env(deg_mode)

    if op in env and callable(env[op]):
        try:
            out = env[op](val)  # type: ignore[operator]
        except (ValueError, OverflowError) as exc:
            raise ValueError(str(exc) or "Math domain error") from exc
        return format_number(out)

    if op == "sq":
        return format_number(val**2)
    if op == "cube":
        return format_number(val**3)
    if op == "inv":
        if val == 0:
            raise ValueError("Division by zero")
        return format_number(1.0 / val)
    if op == "to_deg":
        return format_number(math.degrees(val))
    if op == "to_rad":
        return format_number(math.radians(val))
    if op == "exp":
        try:
            return format_number(math.exp(val))
        except OverflowError as exc:
            raise ValueError("Overflow") from exc

    raise ValueError(f"Unknown unary operation: {op}")


def rect_to_polar(expr: str, deg_mode: bool = False) -> str:
    """Convert 'x, y' rectangular coordinates to 'r ∠ θ°' polar form."""
    parts = [p.strip() for p in expr.split(",")]
    if len(parts) != 2 or not parts[0] or not parts[1]:
        raise ValueError("Enter two values as: x, y")
    x = evaluate_expression(parts[0], deg_mode=deg_mode)
    y = evaluate_expression(parts[1], deg_mode=deg_mode)
    r = round(math.hypot(x, y), 4)
    theta_deg = round(math.degrees(math.atan2(y, x)), 4)
    return f"{format_number(r)} ∠ {format_number(theta_deg)}°"


def polar_to_rect(expr: str, deg_mode: bool = False) -> str:
    """Convert 'r, θ°' polar coordinates to 'x + yi' rectangular form."""
    parts = [p.strip() for p in expr.split(",")]
    if len(parts) != 2 or not parts[0] or not parts[1]:
        raise ValueError("Enter two values as: r, θ°")
    r = evaluate_expression(parts[0], deg_mode=deg_mode)
    theta_deg = evaluate_expression(parts[1], deg_mode=deg_mode)
    x = round(r * math.cos(math.radians(theta_deg)), 4)
    y = round(r * math.sin(math.radians(theta_deg)), 4)
    sign = "-" if y < 0 else "+"
    return f"{format_number(x)} {sign} {format_number(abs(y))}i"


def _parse_sympy(expr: str) -> sp.Expr:
    """Normalize trigonometric aliases and parse a symbolic expression in x."""
    cleaned = (
        expr.strip()
        .replace("×", "*")
        .replace("÷", "/")
        .replace("−", "-")
        .replace("π", "pi")
        .replace("√", "sqrt")
    )
    if not cleaned:
        raise ValueError("Empty expression")

    # Map standard calculator names to SymPy equivalents
    cleaned = re.sub(r"\bacosec\b", "acsc", cleaned)
    cleaned = re.sub(r"\bcosec\b", "csc", cleaned)
    cleaned = re.sub(r"\bln\b", "log", cleaned)

    x = sp.Symbol("x")
    local_dict = {
        "x": x,
        "pi": sp.pi,
        "e": sp.E,
        "sin": sp.sin,
        "cos": sp.cos,
        "tan": sp.tan,
        "csc": sp.csc,
        "sec": sp.sec,
        "cot": sp.cot,
        "asin": sp.asin,
        "acos": sp.acos,
        "atan": sp.atan,
        "acsc": sp.acsc,
        "asec": sp.asec,
        "acot": sp.acot,
        "sinh": sp.sinh,
        "cosh": sp.cosh,
        "tanh": sp.tanh,
        "sqrt": sp.sqrt,
        "log": sp.log,
        "exp": sp.exp,
    }
    try:
        parsed = parse_expr(cleaned, local_dict=local_dict, transformations=_SYMPY_TRANSFORMS)
    except Exception as exc:
        raise ValueError("Invalid symbolic expression") from exc
    if not isinstance(parsed, sp.Basic):
        raise ValueError("Invalid symbolic expression")
    return sp.sympify(parsed)


def differentiate_expr(expr: str) -> str:
    """Differentiate an expression with respect to x."""
    x = sp.Symbol("x")
    sym = _parse_sympy(expr)
    return str(sp.simplify(sp.diff(sym, x)))


def integrate_expr(expr: str) -> str:
    """Compute indefinite integral of an expression with respect to x."""
    x = sp.Symbol("x")
    sym = _parse_sympy(expr)
    res = sp.integrate(sym, x)
    return str(sp.simplify(res))


def definite_integrate_expr(raw_input: str) -> str:
    """Compute definite integral from 'expr, lower, upper'."""
    parts = [p.strip() for p in raw_input.split(",")]
    if len(parts) != 3 or not all(parts):
        raise ValueError("Enter as: expr, lower, upper (e.g. x^2, 0, 2)")
    x = sp.Symbol("x")
    sym = _parse_sympy(parts[0])
    lower = _parse_sympy(parts[1])
    upper = _parse_sympy(parts[2])
    res = sp.integrate(sym, (x, lower, upper))
    if res.has(sp.Integral):
        numeric = sp.N(res, 8)
        return str(numeric)
    return str(sp.simplify(res))
