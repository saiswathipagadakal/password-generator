import secrets
import string
print("===== PASSWORD GENERATOR =====")
# Function to validate yes/no choices
def get_choice(message):
    choice = input(message).lower()
    while choice not in ["yes", "no"]:
        print("Invalid input! Enter yes or no.")
        choice = input(message).lower()
    return choice
# Get password length
try:
    length = int(input("Enter password length: "))
except ValueError:
    print("Please enter a valid number.")
    exit()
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
# Validate password length and preferences
name=input("enter your name")
characters+=name
if length <= 0:
    print("Please enter a valid password length.")
elif characters == "":
    print("Please select at least one character type.")
elif length < len(password):
    print("Error: Password length is too short!")
else:
    # Fill remaining password length
    for i in range(length - len(password)):
        password.append(secrets.choice(characters))
    # Shuffle password characters
    secrets.SystemRandom().shuffle(password)
    # Convert list into string
    final_password = "".join(password)
    print("\nYour generated password is:", final_password)
