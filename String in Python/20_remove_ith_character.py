# Question: Write a program for removing i-th character from a string.

s = input("Enter a string: ")
i = int(input("Enter the position to remove (starting from 0): "))

if i >= 0 and i < len(s):
    print("Result:", s[:i] + s[i + 1:])
else:
    print("Invalid position")
