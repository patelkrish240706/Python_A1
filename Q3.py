# # Input a string
# text = input("Enter a string: ")

# # Print characters at even index
# print("Characters at even index are:")

# for i in range(0, len(text), 2):
#     print(text[i])

text = input("Enter a string: ")

print("Characters at even index are:")
for ch in text[::2]:
    print(ch)