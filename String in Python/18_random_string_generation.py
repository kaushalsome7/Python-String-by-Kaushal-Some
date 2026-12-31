# Question: Write a program to generating random strings until a given string is generated.

import random
import string

target = input("Enter the target string: ")
letters = string.ascii_letters + string.digits
attempts = 0

while True:
    generated = ""
    for i in range(len(target)):
        generated = generated + random.choice(letters)

    attempts = attempts + 1

    if generated == target:
        print("Generated string:", generated)
        print("Number of attempts:", attempts)
        break

# This example can take a very long time for a long target string.
