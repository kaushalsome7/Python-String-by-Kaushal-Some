# Question: WAP to calculate the length of a string, avoid space.

s = input("Enter a string: ")
count = 0

for ch in s:
    if ch != " ":
        count = count + 1

print("Length without spaces:", count)
