#!/usr/bin/env python3
"""A simple command-line calculator."""

from __future__ import annotations

import argparse


def calculate(operation: str, a: float, b: float) -> float:
    """Compute a result for two numbers using a basic arithmetic operation."""
    if operation == "add":
        return a + b
    if operation == "sub":
        return a - b
    if operation == "mul":
        return a * b
    if operation == "div":
        if b == 0:
            raise ValueError("Division by zero is not allowed.")
        return a / b
    raise ValueError(f"Unsupported operation: {operation}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Simple calculator")
    parser.add_argument(
        "operation",
        choices=["add", "sub", "mul", "div"],
        help="Operation: add/sub/mul/div",
    )
    parser.add_argument("a", type=float, help="First number")
    parser.add_argument("b", type=float, help="Second number")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    result = calculate(args.operation, args.a, args.b)
    print(result)


if __name__ == "__main__":
    main()
