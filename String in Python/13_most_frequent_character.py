# Question: Write a program to maximum frequency character in String.

s = input("Enter a string: ")

if len(s) == 0:
    print("String is empty")
else:
    max_count = 0
    max_char = ""

    for ch in s:
        count = s.count(ch)
        if count > max_count:
            max_count = count
            max_char = ch

    print("Most frequent character:", max_char)
    print("Frequency:", max_count)
