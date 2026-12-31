# Question: Write a program to find minimum number of rotations to obtain actual string.

s = input("Enter a string: ")
answer = len(s)

if len(s) == 0:
    answer = 0
else:
    for i in range(1, len(s) + 1):
        rotated = s[i:] + s[:i]
        if rotated == s:
            answer = i
            break

print("Minimum rotations:", answer)
