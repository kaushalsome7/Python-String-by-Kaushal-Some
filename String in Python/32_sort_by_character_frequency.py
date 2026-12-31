# Question: Write a program to sort String list by K character frequency.

words = input("Enter strings separated by commas: ").split(",")
ch = input("Enter the character K: ")

# Sort strings by how many times the given character appears.
for i in range(len(words)):
    words[i] = words[i].strip()

for i in range(len(words)):
    for j in range(i + 1, len(words)):
        if words[i].count(ch) > words[j].count(ch):
            words[i], words[j] = words[j], words[i]

print("Sorted strings:", words)
