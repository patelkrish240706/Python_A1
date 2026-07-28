def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    return a / b

# Input numbers
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

# Menu
print("\n1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter your choice: "))

if choice == 1:
    print("Result =", addition(x, y))
elif choice == 2:
    print("Result =", subtraction(x, y))
elif choice == 3:
    print("Result =", multiplication(x, y))
elif choice == 4:
    print("Result =", division(x, y))
else:
    print("Invalid choice")