import re

password = input("Enter password: ")

# Conditions
length = len(password) >= 8
number = re.search(r"\d", password)
uppercase = re.search(r"[A-Z]", password)
special = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)

if length and number and uppercase and special:
    print("Strong Password 💪")
else:
    print("Weak Password ❌")