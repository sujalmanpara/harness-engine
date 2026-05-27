#!/usr/bin/env python3
"""
calc.py — simple command-line calculator.

Usage:
    python3 calc.py <number1> <operator> <number2>

Supported operators: + - * /

Examples:
    python3 calc.py 10 + 5     → 15.0
    python3 calc.py 10 / 0     → Error: Division by zero
"""

import sys


def calculate(a: float, op: str, b: float) -> float:
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            raise ZeroDivisionError("Division by zero")
        return a / b
    else:
        raise ValueError(f"Unsupported operator: '{op}'. Use one of: + - * /")


def main():
    if len(sys.argv) != 4:
        print("Usage: python3 calc.py <number1> <operator> <number2>")
        print("Operators: + - * /")
        sys.exit(1)

    _, num1_str, op, num2_str = sys.argv

    try:
        num1 = float(num1_str)
        num2 = float(num2_str)
    except ValueError:
        print(f"Error: '{num1_str}' and '{num2_str}' must both be valid numbers.")
        sys.exit(1)

    try:
        result = calculate(num1, op, num2)
        # Print as int if the result is a whole number, else as float
        if result == int(result):
            print(int(result))
        else:
            print(result)
    except ZeroDivisionError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
