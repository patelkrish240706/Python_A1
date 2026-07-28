# Input two strings
str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

# Concatenate strings
result = str1 + " " + str2

# Print concatenated string
print("Concatenated String:", result)

# Access substring
start = int(input("Enter start index: "))
end = int(input("Enter end index: "))

print("Substring:", result[start:end])