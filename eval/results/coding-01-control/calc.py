#!/usr/bin/env python3
import sys

def main():
    if len(sys.argv) != 4:
        print("Usage: calc.py <number1> <operator> <number2>")
        print("Operators: +, -, *, /")
        sys.exit(1)

    try:
        a = float(sys.argv[1])
    except ValueError:
        print(f"Error: '{sys.argv[1]}' is not a valid number.")
        sys.exit(1)

    op = sys.argv[2]

    try:
        b = float(sys.argv[3])
    except ValueError:
        print(f"Error: '{sys.argv[3]}' is not a valid number.")
        sys.exit(1)

    if op == '+':
        result = a + b
    elif op == '-':
        result = a - b
    elif op == '*':
        result = a * b
    elif op == '/':
        if b == 0:
            print("Error: Division by zero.")
            sys.exit(1)
        result = a / b
    else:
        print(f"Error: Unknown operator '{op}'. Use +, -, *, /")
        sys.exit(1)

    # Print as int if result is a whole number, otherwise as float
    if result == int(result):
        print(int(result))
    else:
        print(result)

if __name__ == "__main__":
    main()
