# Open source file
source = open("sample.txt", "r")

# Open destination file
destination = open("newfile.txt", "w")

# Read all lines
lines = source.readlines()

# Write only odd-numbered lines
for i in range(len(lines)):
    if (i + 1) % 2 != 0:
        destination.write(lines[i])

# Close files
source.close()
destination.close()

print("Contents copied by skipping even lines.")