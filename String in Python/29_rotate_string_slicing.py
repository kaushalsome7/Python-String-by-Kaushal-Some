# Question: Write a program to perform string slicing in Python to rotate a string.

s = input("Enter a string: ")
k = int(input("Enter number of positions to rotate right: "))

if len(s) > 0:
    k = k % len(s)
    result = s[-k:] + s[:-k]
    if k == 0:
        result = s
    print("Rotated string:", result)
else:
    print("String is empty")
