# Name: Shaumadeep Jana
# Roll Number: ERP-RU-25-11341
# Unit: 2
# Question Number: 2.3

import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []

def calculate(choice, value, second=None):
    if choice == "1":
        if second == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return value / second
    if choice == "2":
        return value + second
    if choice == "3":
        return value ** second
    if choice == "4":
        if value < 0:
            raise NegativeSqrtError("Square root of a negative number is not real.")
        return math.sqrt(value)
    if choice == "5":
        if value <= 0:
            raise ValueError("Logarithm input must be positive.")
        return math.log(value)
    if choice == "6":
        return math.sin(math.radians(value))
    raise ValueError("Invalid menu choice.")

def main():
    while True:
        print("\n--- SCIENTIFIC CALCULATOR ---")
        print("1.Divide 2.Add 3.Power 4.Square root 5.Natural log 6.Sine 0.Exit")
        choice = input("Choose: ")
        if choice == "0":
            break
        try:
            if choice in ("1", "2", "3"):
                a = float(input("First number: "))
                b = float(input("Second number: "))
                result = calculate(choice, a, b)
                expression = f"{a} operation {b}"
            else:
                a = float(input("Enter number/angle: "))
                result = calculate(choice, a)
                expression = f"Choice {choice} of {a}"
        except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as error:
            print("Error:", error)
        else:
            print("Result:", result)
            history.append((expression, result))
        finally:
            print("Audit status: calculation attempt completed.")

    print("\nValid calculation history:")
    for expression, result in history:
        print(expression, "=", result)

if __name__ == "__main__":
    main()
