# Question: Write a program to least Frequent Character in String.

s = input("Enter a string: ")

if len(s) == 0:
    print("String is empty")
else:
    least_count = len(s) + 1
    least_char = ""

    for ch in s:
        count = s.count(ch)
        if count < least_count:
            least_count = count
            least_char = ch

    print("Least frequent character:", least_char)
    print("Frequency:", least_count)
