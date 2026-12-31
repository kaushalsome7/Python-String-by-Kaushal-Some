# Question: Write a program to specific Characters Frequency in String List.

strings = input("Enter strings separated by commas: ").split(",")
ch = input("Enter the character to count: ")

for word in strings:
    word = word.strip()
    print(word, ":", word.count(ch))
