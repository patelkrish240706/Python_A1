# Function to convert decimal to binary
def decimal_to_binary(num):
    binary = ""

    while num > 0:
        remainder = num % 2
        binary = str(remainder) + binary
        num = num // 2

    return binary

# Input
number = int(input("Enter a decimal number: "))

# Special case for 0
if number == 0:
    print("Binary = 0")
else:
    print("Binary =", decimal_to_binary(number))