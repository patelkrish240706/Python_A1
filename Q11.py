# Function to find product of digits
def prodDigits(num):
    product = 1

    while num > 0:
        digit = num % 10
        product = product * digit
        num = num // 10

    return product

# Input
number = int(input("Enter a number: "))

# Function call
print("Product of digits =", prodDigits(number))