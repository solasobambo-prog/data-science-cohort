import math
import csv

# ==========================================
# PART 1: MATH OPERATIONS PROGRAM (Functions)
# ==========================================

# 1. Define helper functions BEFORE calling them
def add_numbers(a, b):
    return a + b

def subtract_numbers(a, b):
    return a - b

def multiply_numbers(a, b):
    return a * b

def divide_numbers(a, b):
    if b == 0:
        return "Error (Cannot divide by zero)"
    return a / b


# 2. Define main() containing the program flow
def main():
    print("Welcome to the Math Operations Program!")
    print("Select an operation:")
    print(" + : Addition")
    print(" - : Subtraction")
    print(" * : Multiplication")
    print(" / : Division")

    operation = input("Enter the operation (+, -, *, /): ").strip()
    value1 = float(input("Enter the first number: "))
    value2 = float(input("Enter the second number: "))

    if operation == "+":
        result = add_numbers(value1, value2)
    elif operation == "-":
        result = subtract_numbers(value1, value2)
    elif operation == "*":
        result = multiply_numbers(value1, value2)
    elif operation == "/":
        result = divide_numbers(value1, value2)
    else:
        print("Invalid operation selected.")
        return

    print(f"The result of {value1} {operation} {value2} is: {result}")


# 3. Call main() at the bottom after all functions are defined
main()


# ==========================================
# PART 2: THE MATH MODULE
# ==========================================
print("\n--- Part 2: Math Module ---")
numbers = [15, 10, 5]
print("Accurate float sum:", math.fsum(numbers))  # Output: 30.0


# ==========================================
# PART 3: WRITING TO A CSV FILE
# ==========================================
print("\n--- Part 3: CSV File Writing ---")
rows = [
    ["Name", "Age", "City"],
    ["Alice", 30, "New York"],
    ["Bob", 25, "Los Angeles"],
    ["Charlie", 35, "Chicago"],
    ["David", 40, "Houston"]
]

with open("data.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(rows)

print("data.csv has been created successfully!")
