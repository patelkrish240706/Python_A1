# Function to check prime number
def isPrime(num):
    if num < 2:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False

    return True

# Function to print twin primes
def printTwinPrimes():
    print("Twin Prime Numbers less than 1000:")

    for i in range(2, 1000):
        if isPrime(i) and isPrime(i + 2):
            print(i, i + 2)

# Function call
printTwinPrimes()