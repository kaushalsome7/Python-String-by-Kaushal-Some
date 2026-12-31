# Question: Write a program to find all close matches of input string from a list.

import difflib

words = input("Enter words separated by commas: ").split(",")
target = input("Enter the word to search: ")

matches = difflib.get_close_matches(target, words)

print("Close matches:", matches)
