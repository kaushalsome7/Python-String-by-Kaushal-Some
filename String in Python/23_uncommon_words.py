# Question: Write a program to find uncommon words from two Strings.

a = input("Enter first string: ").split()
b = input("Enter second string: ").split()

print("Uncommon words:")

for word in a:
    if word not in b:
        print(word)

for word in b:
    if word not in a:
        print(word)
