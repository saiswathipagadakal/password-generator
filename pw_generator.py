
import random
import string

print("===== PASSWORD GENERATOR =====")


def get_choice(message):
    while True:
        choice = input(message).lower().strip()

        if choice == "yes" or choice == "no":
            return choice
        else:
            print("Invalid input! Please enter yes or no.")


# Get password length
while True:
    try:
        length = int(input("Enter password length: "))

        if length > 0:
            break
        else:
            print("Password length must be greater than 0.")

    except ValueError:
        print("Please enter a valid number.")


# Get user preferences
use_uppercase = get_choice("Include uppercase letters? (yes/no): ")
use_lowercase = get_choice("Include lowercase letters? (yes/no): ")
use_digits = get_choice("Include numbers? (yes/no): ")
use_symbols = get_choice("Include special characters? (yes/no): ")


# Create character pool
characters = ""
password = []
if use_uppercase == "yes":
    characters += string.ascii_uppercase

if use_lowercase == "yes":
    characters += string.ascii_lowercase

if use_digits == "yes":
    characters += string.digits

if use_symbols == "yes":
    characters += string.punctuation


# Generate password
if not characters:
    print("Please select at least one character type.")

else:
    

    for i in range(length):
        password.append(random.choice(characters))

    random.shuffle(password)

    final_password = "".join(password)

    print("\nYour generated password is:", final_password)
