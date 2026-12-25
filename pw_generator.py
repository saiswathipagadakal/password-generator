
import secrets
import string

print("===== PASSWORD GENERATOR =====")

length = int(input("Enter password length: "))

use_uppercase = input("Include uppercase letters? (yes/no): ").lower()
use_lowercase = input("Include lowercase letters? (yes/no): ").lower()
use_digits = input("Include numbers? (yes/no): ").lower()
use_symbols = input("Include special characters? (yes/no): ").lower()

characters = ""
password = []

if use_uppercase == "yes":
    characters += string.ascii_uppercase
    password.append(secrets.choice(string.ascii_uppercase))

if use_lowercase == "yes":
    characters += string.ascii_lowercase
    password.append(secrets.choice(string.ascii_lowercase))

if use_digits == "yes":
    characters += string.digits
    password.append(secrets.choice(string.digits))

if use_symbols == "yes":
    characters += string.punctuation
    password.append(secrets.choice(string.punctuation))

if length <= 0:
    print("Please enter a valid password length.")

elif characters == "":
    print("Please select at least one character type.")

elif length < len(password):
    print("Error: Password length is too short!")

else:
    for i in range(length - len(password)):
        password.append(secrets.choice(characters))

    secrets.SystemRandom().shuffle(password)

    final_password = "".join(password)

    print("\nYour generated password is:", final_password)
