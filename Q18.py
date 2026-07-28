# Open file
file = open("sample.txt", "r")

# Read file content
text = file.read()

# Close file
file.close()

# Count character frequency
freq = {}

for ch in text:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

# Display result
print("Character Frequency:")
for ch in freq:
    print(ch, ":", freq[ch])