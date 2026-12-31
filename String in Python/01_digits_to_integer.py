# Question: Write a program to take input a string of digits and convert it to an integer without using int() function.

s = input("Enter digits: ")
number = 0

for ch in s:
    digit = ord(ch) - ord('0')
    number = number * 10 + digit

print("Integer:", number)
