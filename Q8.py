# Global variable
x = 10

def show():
    # Local variable
    x = 20
    print("Local x =", x)

# Function call
show()

# Global variable
print("Global x =", x)