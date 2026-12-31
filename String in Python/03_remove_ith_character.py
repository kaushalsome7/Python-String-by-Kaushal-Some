# Question: WAP to remove i^th character of a string.

s = input("Enter a string: ")
i = int(input("Enter the position to remove (starting from 0): "))

if i >= 0 and i < len(s):
    result = s[:i] + s[i + 1:]
    print("Result:", result)
else:
    print("Invalid position")
