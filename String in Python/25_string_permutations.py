# Question: Write a program to print permutation of a given string using inbuilt function.

from itertools import permutations

s = input("Enter a string: ")
result = permutations(s)

for item in result:
    print("".join(item))
