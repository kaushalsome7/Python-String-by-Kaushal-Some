# Question: Write a program to find words that are greater than the given length k.

s = input("Enter a sentence: ")
k = int(input("Enter the value of k: "))
words = s.split()

for word in words:
    if len(word) > k:
        print(word)
