# Question: Write a program to word location in String.

s = input("Enter a sentence: ")
target = input("Enter the word to find: ")
words = s.split()
found = False

for i in range(len(words)):
    if words[i] == target:
        print("Word found at position:", i)
        found = True

if not found:
    print("Word not found")
