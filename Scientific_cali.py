"""Modern dark-themed Scientific & Symbolic Calculator using Tkinter and SymPy."""

from __future__ import annotations

import tkinter as tk
from typing import Callable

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

# Color tokens (Aerospace Dark Slate)
BG_APP = "#0b111e"
BG_DISPLAY = "#111827"
BORDER_SUBTLE = "#1e293b"
BG_DIGIT = "#0f172a"
BG_SCI = "#172033"
BG_CALC = "#1e1b4b"
BG_OP = "#1e293b"
BG_CLEAR = "#311826"
BG_EQ = "#10b981"

FG_PRIMARY = "#f8fafc"
FG_MUTED = "#94a3b8"
FG_ACCENT = "#38bdf8"
FG_CALC = "#a5b4fc"
FG_WARN = "#fbbf24"
FG_ERROR = "#fb7185"
FG_OK = "#34d399"


class ScientificCalculatorApp:
    """Tkinter GUI controller for numeric, coordinate, and symbolic calculus ops."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Scientific & Symbolic Calculator")
        self.root.configure(bg=BG_APP)
        self.root.geometry("800x580")
        self.root.minsize(700, 500)

        self.deg_mode = False
        self.trig_popup: tk.Toplevel | None = None

        self.history_var = tk.StringVar(value="Ready")
        self.status_var = tk.StringVar(
            value="Tip: Definite integral syntax → expr, lower, upper  |  Polar → x, y"
        )

        self._build_ui()
        self._bind_keys()

    def _build_ui(self) -> None:
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(2, weight=1)

        # --- Top Bar ---
        top_bar = tk.Frame(self.root, bg=BG_APP, padx=16, pady=12)
        top_bar.grid(row=0, column=0, sticky="ew")
        top_bar.grid_columnconfigure(0, weight=1)

        title_wrap = tk.Frame(top_bar, bg=BG_APP)
        title_wrap.grid(row=0, column=0, sticky="w")
        tk.Label(
            title_wrap,
            text="SCIENTIFIC & SYMBOLIC CALCULATOR",
            font=("Segoe UI", 11, "bold"),
            fg=FG_ACCENT,
            bg=BG_APP,
        ).pack(side=tk.LEFT)
        tk.Label(
            title_wrap,
            text="  ·  Python + SymPy",
            font=("Consolas", 10),
            fg=FG_MUTED,
            bg=BG_APP,
        ).pack(side=tk.LEFT)

        controls_wrap = tk.Frame(top_bar, bg=BG_APP)
        controls_wrap.grid(row=0, column=1, sticky="e")

        self.mode_btn = tk.Button(
            controls_wrap,
            text="MODE: RAD",
            font=("Consolas", 10, "bold"),
            fg=FG_PRIMARY,
            bg="#334155",
            activebackground="#475569",
            activeforeground=FG_PRIMARY,
            relief=tk.FLAT,
            padx=12,
            pady=4,
            cursor="hand2",
            command=self.toggle_angle_mode,
        )
        self.mode_btn.pack(side=tk.LEFT, padx=(0, 8))

        # --- Display Panel ---
        disp_card = tk.Frame(
            self.root,
            bg=BG_DISPLAY,
            padx=16,
            pady=12,
            highlightthickness=1,
            highlightbackground=BORDER_SUBTLE,
        )
        disp_card.grid(row=1, column=0, sticky="ew", padx=16, pady=(0, 12))
        disp_card.grid_columnconfigure(0, weight=1)

        tk.Label(
            disp_card,
            textvariable=self.history_var,
            font=("Consolas", 10),
            fg=FG_MUTED,
            bg=BG_DISPLAY,
            anchor="e",
        ).grid(row=0, column=0, sticky="ew")

        self.entry = tk.Entry(
            disp_card,
            font=("Consolas", 24, "bold"),
            fg=FG_PRIMARY,
            bg=BG_DISPLAY,
            insertbackground=FG_ACCENT,
            relief=tk.FLAT,
            justify=tk.RIGHT,
            borderwidth=0,
        )
        self.entry.grid(row=1, column=0, sticky="ew", pady=(4, 6))
        self.entry.focus_set()

        self.status_lbl = tk.Label(
            disp_card,
            textvariable=self.status_var,
            font=("Segoe UI", 9),
            fg=FG_MUTED,
            bg=BG_DISPLAY,
            anchor="w",
        )
        self.status_lbl.grid(row=2, column=0, sticky="ew")

        # --- Button Grid (8 columns x 7 rows) ---
        grid_frame = tk.Frame(self.root, bg=BG_APP, padx=14)
        grid_frame.grid(row=2, column=0, sticky="nsew", pady=(0, 14))

        for c in range(8):
            grid_frame.grid_columnconfigure(c, weight=1, uniform="col")
        for r in range(7):
            grid_frame.grid_rowconfigure(r, weight=1, uniform="row")

        layout: list[list[tuple[str, str, Callable[[], None]]]] = [
            [
                ("deg", "sci", lambda: self._run_unary("to_deg", "deg")),
                ("rad", "sci", lambda: self._run_unary("to_rad", "rad")),
                ("sin", "sci", lambda: self._run_unary("sin", "sin")),
                ("cos", "sci", lambda: self._run_unary("cos", "cos")),
                ("tan", "sci", lambda: self._run_unary("tan", "tan")),
                ("asin", "sci", lambda: self._run_unary("asin", "asin")),
                ("acos", "sci", lambda: self._run_unary("acos", "acos")),
                ("atan", "sci", lambda: self._run_unary("atan", "atan")),
            ],
            [
                ("(", "op", lambda: self._insert("(")),
                (")", "op", lambda: self._insert(")")),
                ("sinh", "sci", lambda: self._run_unary("sinh", "sinh")),
                ("cosh", "sci", lambda: self._run_unary("cosh", "cosh")),
                ("tanh", "sci", lambda: self._run_unary("tanh", "tanh")),
                ("x²", "sci", lambda: self._run_unary("sq", "sq")),
                ("x³", "sci", lambda: self._run_unary("cube", "cube")),
                ("xʸ", "sci", lambda: self._insert("^")),
            ],
            [
                ("√", "sci", lambda: self._run_unary("sqrt", "√")),
                ("∛", "sci", lambda: self._run_unary("cbrt", "∛")),
                ("ln", "sci", lambda: self._run_unary("ln", "ln")),
                ("log", "sci", lambda: self._run_unary("log", "log")),
                ("eˣ", "sci", lambda: self._run_unary("exp", "exp")),
                ("Del", "clear", self.backspace),
                ("C", "clear", self.clear),
                ("÷", "op", lambda: self._insert("÷")),
            ],
            [
                ("7", "digit", lambda: self._insert("7")),
                ("8", "digit", lambda: self._insert("8")),
                ("9", "digit", lambda: self._insert("9")),
                ("×", "op", lambda: self._insert("×")),
                ("x!", "sci", lambda: self._run_unary("fact", "fact")),
                ("1/x", "sci", lambda: self._run_unary("inv", "1/")),
                ("D(x)", "calc", self.differentiate),
                ("∫f(x)", "calc", self.integrate),
            ],
            [
                ("4", "digit", lambda: self._insert("4")),
                ("5", "digit", lambda: self._insert("5")),
                ("6", "digit", lambda: self._insert("6")),
                ("−", "op", lambda: self._insert("-")),
                ("π", "sci", lambda: self._insert("π")),
                ("e", "sci", lambda: self._insert("e")),
                ("∫ₐᵇ", "calc", self.definite_integrate),
                ("csc(x)", "calc", lambda: self._insert("csc(x)")),
            ],
            [
                ("1", "digit", lambda: self._insert("1")),
                ("2", "digit", lambda: self._insert("2")),
                ("3", "digit", lambda: self._insert("3")),
                ("+", "op", lambda: self._insert("+")),
                ("×10ⁿ", "sci", lambda: self._insert("*10^")),
                ("x", "calc", lambda: self._insert("x")),
                ("sec(x)", "calc", lambda: self._insert("sec(x)")),
                ("cot(x)", "calc", lambda: self._insert("cot(x)")),
            ],
            [
                ("0", "digit", lambda: self._insert("0")),
                (".", "digit", lambda: self._insert(".")),
                (",", "digit", lambda: self._insert(",")),
                ("%", "op", lambda: self._insert("%")),
                ("=", "eq", self.evaluate),
                ("pol", "sci", self.to_polar),
                ("rect", "sci", self.to_rect),
                ("More", "calc", self.open_more_trig),
            ],
        ]

        style_map = {
            "digit": (BG_DIGIT, FG_PRIMARY, "#1e293b"),
            "op": (BG_OP, FG_ACCENT, "#334155"),
            "sci": (BG_SCI, "#cbd5e1", "#23314d"),
            "calc": (BG_CALC, FG_CALC, "#2b2868"),
            "clear": (BG_CLEAR, FG_ERROR, "#472135"),
            "eq": (BG_EQ, "#042f2e", "#34d399"),
        }

        for r_idx, row in enumerate(layout):
            for c_idx, (label, kind, cmd) in enumerate(row):
                bg, fg, hover_bg = style_map[kind]
                btn = tk.Button(
                    grid_frame,
                    text=label,
                    font=("Segoe UI", 12, "bold"),
                    bg=bg,
                    fg=fg,
                    activebackground=hover_bg,
                    activeforeground=fg,
                    relief=tk.FLAT,
                    borderwidth=0,
                    cursor="hand2",
                    command=cmd,
                )
                btn.grid(row=r_idx, column=c_idx, sticky="nsew", padx=3, pady=3)
                btn.bind("<Enter>", lambda _e, b=btn, h=hover_bg: b.configure(bg=h))
                btn.bind("<Leave>", lambda _e, b=btn, orig=bg: b.configure(bg=orig))

    def _bind_keys(self) -> None:
        self.root.bind("<Return>", lambda _e: self.evaluate())
        self.root.bind("<KP_Enter>", lambda _e: self.evaluate())
        self.root.bind("<Escape>", lambda _e: self.clear())

    def _set_status(self, message: str, is_error: bool = False) -> None:
        self.status_var.set(message)
        self.status_lbl.configure(fg=FG_ERROR if is_error else FG_OK)

    def _set_result(self, history_text: str, value_text: str) -> None:
        self.history_var.set(history_text)
        self.entry.delete(0, tk.END)
        self.entry.insert(0, value_text)
        self.entry.icursor(tk.END)
        self._set_status("OK", is_error=False)

    def _insert(self, text: str) -> None:
        try:
            pos = self.entry.index(tk.INSERT)
        except tk.TclError:
            pos = tk.END
        self.entry.insert(pos, text)
        self.entry.focus_set()

    def backspace(self) -> None:
        current = self.entry.get()
        if not current:
            return
        pos = self.entry.index(tk.INSERT)
        if pos > 0:
            self.entry.delete(pos - 1, pos)

    def clear(self) -> None:
        self.entry.delete(0, tk.END)
        self.history_var.set("Cleared")
        self.status_var.set(
            "Tip: Definite integral syntax → expr, lower, upper  |  Polar → x, y"
        )
        self.status_lbl.configure(fg=FG_MUTED)

    def toggle_angle_mode(self) -> None:
        self.deg_mode = not self.deg_mode
        if self.deg_mode:
            self.mode_btn.configure(text="MODE: DEG", bg="#0284c7")
            self._set_status("Angle mode switched to Degrees", is_error=False)
        else:
            self.mode_btn.configure(text="MODE: RAD", bg="#334155")
            self._set_status("Angle mode switched to Radians", is_error=False)

    def evaluate(self) -> None:
        expr = self.entry.get().strip()
        if not expr:
            self._set_status("Enter an expression first", is_error=True)
            return
        try:
            val = evaluate_expression(expr, deg_mode=self.deg_mode)
            self._set_result(f"{expr} =", format_number(val))
        except ValueError as exc:
            self._set_status(str(exc), is_error=True)

    def _run_unary(self, op: str, label: str) -> None:
        expr = self.entry.get().strip()
        if not expr:
            self._set_status(f"Enter a value before applying {label}", is_error=True)
            return
        try:
            res = apply_unary(op, expr, deg_mode=self.deg_mode)
            unit = "°" if self.deg_mode and op in {"sin", "cos", "tan"} else ""
            self._set_result(f"{label}({expr}{unit}) =", res)
        except ValueError as exc:
            self._set_status(str(exc), is_error=True)

    def to_polar(self) -> None:
        expr = self.entry.get().strip()
        try:
            res = rect_to_polar(expr, deg_mode=self.deg_mode)
            self._set_result(f"pol({expr}) =", res)
        except ValueError as exc:
            self._set_status(str(exc), is_error=True)

    def to_rect(self) -> None:
        expr = self.entry.get().strip()
        try:
            res = polar_to_rect(expr, deg_mode=self.deg_mode)
            self._set_result(f"rect({expr}) =", res)
        except ValueError as exc:
            self._set_status(str(exc), is_error=True)

    def differentiate(self) -> None:
        expr = self.entry.get().strip()
        try:
            res = differentiate_expr(expr)
            self._set_result(f"d/dx ({expr}) =", res)
        except ValueError as exc:
            self._set_status(str(exc), is_error=True)

    def integrate(self) -> None:
        expr = self.entry.get().strip()
        try:
            res = integrate_expr(expr)
            self._set_result(f"∫ ({expr}) dx =", res)
        except ValueError as exc:
            self._set_status(str(exc), is_error=True)

    def definite_integrate(self) -> None:
        expr = self.entry.get().strip()
        try:
            res = definite_integrate_expr(expr)
            self._set_result(f"∫ ({expr}) dx =", res)
        except ValueError as exc:
            self._set_status(str(exc), is_error=True)

    def open_more_trig(self) -> None:
        """Open secondary inverse/hyperbolic trig palette using Toplevel (safe single Tk root)."""
        if self.trig_popup is not None and self.trig_popup.winfo_exists():
            self.trig_popup.lift()
            return

        popup = tk.Toplevel(self.root)
        popup.title("Inverse & Hyperbolic Trig")
        popup.configure(bg=BG_APP, padx=12, pady=12)
        popup.resizable(False, False)
        self.trig_popup = popup

        items = [
            ("acsc(x)", "acsc(x)"),
            ("asec(x)", "asec(x)"),
            ("acot(x)", "acot(x)"),
            ("asinh(x)", "asinh(x)"),
            ("acosh(x)", "acosh(x)"),
            ("atanh(x)", "atanh(x)"),
        ]

        for idx, (label, token) in enumerate(items):
            r, c = divmod(idx, 3)
            btn = tk.Button(
                popup,
                text=label,
                font=("Segoe UI", 11, "bold"),
                width=9,
                height=2,
                bg=BG_CALC,
                fg=FG_CALC,
                activebackground="#2b2868",
                activeforeground=FG_CALC,
                relief=tk.FLAT,
                cursor="hand2",
                command=lambda t=token: self._insert(t),
            )
            btn.grid(row=r, column=c, padx=4, pady=4)


def main() -> None:
    root = tk.Tk()
    ScientificCalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
