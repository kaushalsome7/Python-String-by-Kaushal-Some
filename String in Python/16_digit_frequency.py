# Question: Write a program to frequency of numbers in String.

s = input("Enter a string: ")

for digit in "0123456789":
    count = s.count(digit)
    if count > 0:
        print(digit, ":", count)
