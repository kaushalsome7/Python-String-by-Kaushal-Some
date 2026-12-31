# Question: Write a program to capitalize the first and last character of each word in a string.

s = input("Enter a sentence: ")
words = s.split()
result = []

for word in words:
    if len(word) == 1:
        new_word = word.upper()
    else:
        new_word = word[0].upper() + word[1:-1] + word[-1].upper()
    result.append(new_word)

print("Result:", " ".join(result))
