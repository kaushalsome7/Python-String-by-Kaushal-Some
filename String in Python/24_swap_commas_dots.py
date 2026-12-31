# Question: Write a program to swap commas and dots in a String.

s = input("Enter a string: ")
s = s.replace(",", "#")
s = s.replace(".", ",")
s = s.replace("#", ".")

print("After swapping:", s)
