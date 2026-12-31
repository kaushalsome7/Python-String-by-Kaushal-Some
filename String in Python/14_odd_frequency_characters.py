# Question: Write a program to odd Frequency Characters.

s = input("Enter a string: ")
checked = ""

for ch in s:
    if ch not in checked:
        checked = checked + ch
        if s.count(ch) % 2 == 1:
            print(ch, ":", s.count(ch))
