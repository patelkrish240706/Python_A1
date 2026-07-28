# Function to find sum of cubes of digits
def cubesum(num):
    total = 0
    temp = num

    while temp > 0:
        digit = temp % 10
        total = total + (digit ** 3)
        temp = temp // 10

    return total

# Function to check Armstrong number
def isArmstrong(num):
    return cubesum(num) == num

# Function to print Armstrong numbers
def PrintArmstrong(limit):
    print("Armstrong numbers are:")
    for i in range(1, limit + 1):
        if isArmstrong(i):
            print(i)

# Input
n = int(input("Enter a number: "))

# Check Armstrong
if isArmstrong(n):
    print(n, "is an Armstrong number")
else:
    print(n, "is not an Armstrong number")

# Print Armstrong numbers up to n
PrintArmstrong(n)