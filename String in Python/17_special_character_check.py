# Question: Write a program to check if a string contains any special character.

s = input("Enter a string: ")
found = False

for ch in s:
    if not ch.isalnum() and ch != " ":
        found = True
        print("Special character:", ch)

if found:
    print("String contains special character")
else:
    print("No special character found")
