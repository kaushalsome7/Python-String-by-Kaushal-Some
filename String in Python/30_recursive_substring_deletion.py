# Question: Write a program to use string slicing in Python to check if a string can become empty by recursive deletion.

s = input("Enter the original string: ")
part = input("Enter the substring to delete: ")

if part == "":
    print("Substring cannot be empty")
else:
    while part in s:
        position = s.find(part)
        s = s[:position] + s[position + len(part):]

    if s == "":
        print("String can become empty")
    else:
        print("String cannot become empty")
        print("Remaining string:", s)
