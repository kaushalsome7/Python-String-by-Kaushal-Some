# Question: Write a program to split and join a string.

s = input("Enter a sentence: ")
words = s.split()

print("After splitting:", words)

separator = input("Enter a joining separator: ")
result = separator.join(words)

print("After joining:", result)
