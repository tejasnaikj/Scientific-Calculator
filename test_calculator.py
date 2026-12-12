"""Unit tests for calc_engine numeric, coordinate, SymPy calculus, and Vercel API handler."""

import json
import math
import unittest

import sympy as sp

from api.calculate import handle_calculation
from calc_engine import (
    apply_unary,
    definite_integrate_expr,
    differentiate_expr,
    evaluate_expression,
    format_number,
    integrate_expr,
    polar_to_rect,
    rect_to_polar,
)


class TestCalcEngine(unittest.TestCase):
    def test_arithmetic_and_implicit_mult(self) -> None:
        self.assertEqual(format_number(evaluate_expression("2×(3+4)÷7")), "2")
        self.assertEqual(format_number(evaluate_expression("2π")), format_number(2 * math.pi))
        self.assertEqual(format_number(evaluate_expression("2^5")), "32")

    def test_deg_and_rad_trig(self) -> None:
        self.assertEqual(apply_unary("sin", "30", deg_mode=True), "0.5")
        self.assertEqual(apply_unary("cos", "60", deg_mode=True), "0.5")
        self.assertEqual(apply_unary("asin", "0.5", deg_mode=True), "30")
        self.assertEqual(apply_unary("sin", "pi/2", deg_mode=False), "1")

    def test_negative_cube_root_and_factorial(self) -> None:
        self.assertEqual(apply_unary("cbrt", "-8"), "-2")
        self.assertEqual(apply_unary("fact", "5"), "120")
        with self.assertRaises(ValueError):
            apply_unary("fact", "-1")
        with self.assertRaises(ValueError):
            apply_unary("fact", "2.5")

    def test_error_handling_and_security(self) -> None:
        with self.assertRaises(ValueError):
            evaluate_expression("")
        with self.assertRaises(ValueError):
            evaluate_expression("1/0")
        with self.assertRaises(ValueError):
            evaluate_expression("__import__('os').system('echo pwned')")

    def test_polar_rect_quadrants_and_zero_x(self) -> None:
        self.assertEqual(rect_to_polar("0, 5"), "5 ∠ 90°")
        self.assertEqual(rect_to_polar("-1, 1"), "1.4142 ∠ 135°")
        self.assertEqual(rect_to_polar("3, 4"), "5 ∠ 53.1301°")
        self.assertEqual(polar_to_rect("5, 90"), "0 + 5i")
        self.assertEqual(polar_to_rect("5, -90"), "0 - 5i")

    def test_sympy_calculus_and_csc_aliases(self) -> None:
        self.assertEqual(differentiate_expr("x^3 + 2x"), "3*x**2 + 2")
        self.assertEqual(integrate_expr("3*x**2"), "x**3")
        self.assertEqual(differentiate_expr("cosec(x)"), "-cot(x)*csc(x)")
        self.assertEqual(integrate_expr("cos(x)"), "sin(x)")
        x = sp.Symbol("x")
        self.assertEqual(
            sp.simplify(sp.sympify(integrate_expr("csc(x)**2")) + sp.cot(x)), 0
        )
        self.assertEqual(definite_integrate_expr("x^2, 0, 3"), "9")
        with self.assertRaises(ValueError):
            definite_integrate_expr("x^2, 0")

    def test_vercel_api_dispatch(self) -> None:
        out = handle_calculation({"action": "eval", "expr": "2×(3+4)"})
        self.assertEqual(out["result"], "14")
        out_diff = handle_calculation({"action": "diff", "expr": "cosec(x)"})
        self.assertEqual(out_diff["result"], "-cot(x)*csc(x)")
        out_def = handle_calculation({"action": "def_integrate", "expr": "x^2, 0, 3"})
        self.assertEqual(out_def["result"], "9")
        out_pol = handle_calculation({"action": "polar", "expr": "0, 5"})
        self.assertEqual(out_pol["result"], "5 ∠ 90°")
        # Ensure JSON serializable
        json.dumps(out_def)


if __name__ == "__main__":
    unittest.main()
