# Question: Python program to check if a string has at least one letter and one number.

s = input("Enter a string: ")
has_letter = False
has_number = False

for ch in s:
    if ch.isalpha():
        has_letter = True
    if ch.isdigit():
        has_number = True

if has_letter and has_number:
    print("String has at least one letter and one number")
else:
    print("String does not have both")
