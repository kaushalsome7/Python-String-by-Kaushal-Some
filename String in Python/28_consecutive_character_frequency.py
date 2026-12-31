# Question: Write a program to find consecutive characters frequency.

s = input("Enter a string: ")

if len(s) > 0:
    current = s[0]
    count = 1

    for i in range(1, len(s)):
        if s[i] == current:
            count = count + 1
        else:
            print(current, ":", count)
            current = s[i]
            count = 1

    print(current, ":", count)
