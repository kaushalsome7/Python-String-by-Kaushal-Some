# Question: WAP to print even length words in a string.

s = input("Enter a sentence: ")
words = s.split()

for word in words:
    if len(word) % 2 == 0:
        print(word)
