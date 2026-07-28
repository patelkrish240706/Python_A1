# Function to check common member
def common_member(list1, list2):
    for item in list1:
        if item in list2:
            return True
    return False

# Input first list
list1 = list(map(int, input("Enter first list elements: ").split()))

# Input second list
list2 = list(map(int, input("Enter second list elements: ").split()))

# Check and print result
print(common_member(list1, list2))