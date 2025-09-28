
import argparse

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b

def main():
    parser = argparse.ArgumentParser(description="A simple calculator CLI tool.")
    parser.add_argument("operation", choices=["add", "subtract", "multiply", "divide"], help="The operation to perform.")
    parser.add_argument("num1", type=float, help="The first number.")
    parser.add_argument("num2", type=float, help="The second number.")

    args = parser.parse_args()

    result = None
    if args.operation == "add":
        result = add(args.num1, args.num2)
    elif args.operation == "subtract":
        result = subtract(args.num1, args.num2)
    elif args.operation == "multiply":
        result = multiply(args.num1, args.num2)
    elif args.operation == "divide":
        try:
            result = divide(args.num1, args.num2)
        except ValueError as e:
            print(f"Error: {e}")
            return

    print(f"Result: {result}")

if __name__ == "__main__":
    main()

