"""Vercel Python Serverless Function exposing calc_engine over HTTP JSON and serving public/index.html."""

from __future__ import annotations

import json
import sys
from http.server import BaseHTTPRequestHandler
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from calc_engine import (  # noqa: E402
    apply_unary,
    definite_integrate_expr,
    differentiate_expr,
    evaluate_expression,
    format_number,
    integrate_expr,
    polar_to_rect,
    rect_to_polar,
)


def handle_calculation(payload: dict[str, object]) -> dict[str, str]:
    """Dispatch calculator action and return formatted result + history."""
    action = str(payload.get("action", "eval"))
    expr = str(payload.get("expr", "")).strip()
    op = str(payload.get("op", ""))
    deg_mode = bool(payload.get("degMode", False))

    if action == "eval":
        val = evaluate_expression(expr, deg_mode=deg_mode)
        return {"result": format_number(val), "history": f"{expr} ="}

    if action == "unary":
        res = apply_unary(op, expr, deg_mode=deg_mode)
        unit = "°" if deg_mode and op in {"sin", "cos", "tan", "csc", "sec", "cot"} else ""
        return {"result": res, "history": f"{op}({expr}{unit}) ="}

    if action == "polar":
        return {"result": rect_to_polar(expr, deg_mode=deg_mode), "history": f"pol({expr}) ="}

    if action == "rect":
        return {"result": polar_to_rect(expr, deg_mode=deg_mode), "history": f"rect({expr}) ="}

    if action == "diff":
        return {"result": differentiate_expr(expr), "history": f"d/dx ({expr}) ="}

    if action == "integrate":
        return {"result": integrate_expr(expr), "history": f"∫ ({expr}) dx ="}

    if action == "def_integrate":
        return {"result": definite_integrate_expr(expr), "history": f"∫ ({expr}) dx ="}

    raise ValueError(f"Unsupported action: {action}")


class handler(BaseHTTPRequestHandler):
    """Vercel Python entrypoint handler for both API and fallback HTML routes."""

    def _send_bytes(self, status: int, content_type: str, raw: bytes) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def _send_json(self, status: int, body: dict[str, object]) -> None:
        self._send_bytes(
            status,
            "application/json; charset=utf-8",
            json.dumps(body).encode("utf-8"),
        )

    def do_GET(self) -> None:
        path = self.path.split("?", 1)[0]
        if path.startswith("/api"):
            self._send_json(
                200,
                {
                    "status": "ok",
                    "service": "Scientific & Symbolic Calculator API",
                    "endpoint": "POST /api/calculate",
                },
            )
            return

        index_file = ROOT_DIR / "public" / "index.html"
        if index_file.exists():
            self._send_bytes(200, "text/html; charset=utf-8", index_file.read_bytes())
            return

        self._send_json(404, {"error": "Not found"})

    def do_POST(self) -> None:
        path = self.path.split("?", 1)[0]
        if not path.startswith("/api"):
            self._send_json(404, {"error": "Not found"})
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0

        if length <= 0 or length > 16384:
            self._send_json(400, {"error": "Invalid request payload size"})
            return

        try:
            raw_body = self.rfile.read(length).decode("utf-8")
            payload = json.loads(raw_body)
            if not isinstance(payload, dict):
                raise ValueError("JSON body must be an object")
            result = handle_calculation(payload)
            self._send_json(200, result)
        except json.JSONDecodeError:
            self._send_json(400, {"error": "Malformed JSON payload"})
        except ValueError as exc:
            self._send_json(400, {"error": str(exc)})
        except Exception:
            self._send_json(500, {"error": "Internal calculation error"})
