# Question: Write a program uppercase Half String.

s = input("Enter a string: ")
middle = len(s) // 2

# Convert the second half into uppercase.
first_half = s[:middle]
second_half = s[middle:].upper()

print("Result:", first_half + second_half)
