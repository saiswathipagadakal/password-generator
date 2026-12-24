
import random
import string

print("===== PASSWORD GENERATOR =====")

# Get password length
length = int(input("Enter password length: "))

# Get character preferences
use_uppercase = input("Include uppercase letters? (yes/no): ").lower()
use_lowercase = input("Include lowercase letters? (yes/no): ").lower()
use_digits = input("Include numbers? (yes/no): ").lower()
use_symbols = input("Include special characters? (yes/no): ").lower()

# Create character pool
characters = ""

if use_uppercase == "yes":
    characters += string.ascii_uppercase

if use_lowercase == "yes":
    characters += string.ascii_lowercase

if use_digits == "yes":
    characters += string.digits

if use_symbols == "yes":
    characters += string.punctuation

# Validate input
if length <= 0:
    print("Please enter a valid password length.")

elif characters == "":
    print("Please select at least one character type.")

else:
    # Generate random password
    password = ""

    for i in range(length):
        password += random.choice(characters)

    print("\nYour generated password is:", password)
