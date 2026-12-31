# Question: Write a program to count the Number of matching characters in a pair of string.

a = input("Enter first string: ")
b = input("Enter second string: ")
common = ""

for ch in a:
    if ch in b and ch not in common:
        common = common + ch

print("Matching characters:", common)
print("Number of matching characters:", len(common))
