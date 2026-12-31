# Question: Write a program to remove all duplicates from a given string in Python, keeping the first character only.

s = input("Enter a string: ")
result = ""

for ch in s:
    if ch not in result:
        result = result + ch

print("String after removing duplicates:", result)
