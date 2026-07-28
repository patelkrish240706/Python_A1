# Input number of elements
n = int(input("Enter number of elements: "))

numbers = []

# Input elements
for i in range(n):
    num = int(input("Enter number: "))
    numbers.append(num)

positive_sum = 0
negative_sum = 0

# Find sums
for num in numbers:
    if num > 0:
        positive_sum += num
    elif num < 0:
        negative_sum += num

# Display result
print("Sum of Positive Numbers =", positive_sum)
print("Sum of Negative Numbers =", negative_sum)