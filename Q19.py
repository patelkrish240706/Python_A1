# Open file
file = open("sample.txt", "r")

# Read file content
text = file.read()

# Close file
file.close()

# Convert text into words
words = text.split()

# Get unique words
unique_words = set(words)

# Sort words alphabetically
sorted_words = sorted(unique_words)

# Display result
print("Unique words in alphabetical order:")
for word in sorted_words:
    print(word)