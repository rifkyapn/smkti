import random

char = "abcdefghijklmnopqrstuvwxyz"
password = ""

for i in range(6):
    password += random.choice(char)

print("Password:", password)
