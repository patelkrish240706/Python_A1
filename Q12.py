# User-defined function
def is_odd(num):
    return num % 2 != 0

# Input number of elements
n = int(input("How many numbers? "))

numbers = []

# Input elements
for i in range(n):
    num = int(input("Enter number: "))
    numbers.append(num)

# Filter odd numbers
odd_numbers = list(filter(is_odd, numbers))

# Display result
print("Odd numbers are:", odd_numbers)