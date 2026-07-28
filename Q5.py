largest = 0
print("Enter 10 numbers:")
for i in range(10):
    num = int(input("Enter number: "))

    if num % 2 != 0 and num > largest:
        largest = num

if largest == 0:
    print("No odd number found")
else:
    print("Largest odd number is:", largest)