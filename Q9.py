# Input a word
word = input("Enter a word: ")

# Count letters
letters = len(word)

# Count vowels
vowels = 0
for ch in word.lower():
    if ch in "aeiou":
        vowels += 1

# Calculate percentage
percentage = (vowels / letters) * 100

# Store in dictionary
result = {
    "Letters": letters,
    "Vowels": vowels,
    "Vowel Percentage": percentage
}

# Display result
print(result)