
# Basic Calculator Application

# Addition
def addition(a, b):
    return a + b

# Subtraction
def subtraction(a, b):
    return a - b

# Multiplication
def multiplication(a, b):
    return a * b

# Division
def division(a, b):
    if b == 0:
        return "Division by zero is not possible"
    return a / b

# Get input from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Display results
print("Addition:", addition(num1, num2))
print("Subtraction:", subtraction(num1, num2))
print("Multiplication:", multiplication(num1, num2))
print("Division:", division(num1, num2))
