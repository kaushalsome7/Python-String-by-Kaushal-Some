# Question: Write a program to take binary input numbers and convert it to an integer without using int() function.

binary = input("Enter a binary number: ")
number = 0

for bit in binary:
    number = number * 2
    if bit == '1':
        number = number + 1

print("Integer:", number)
