# Question: Write a program to accept the strings which contain all vowels.

s = input("Enter a string: ").lower()
vowels = "aeiou"
all_present = True

for vowel in vowels:
    if vowel not in s:
        all_present = False

if all_present:
    print("Accepted: all vowels are present")
else:
    print("Rejected: all vowels are not present")
