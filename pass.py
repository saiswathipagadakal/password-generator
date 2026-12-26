
import secrets
import string

print("===== PASSWORD GENERATOR =====")

length = int(input("Enter password length: "))

uppercase = input("Include uppercase letters? (yes/no): ").lower()
lowercase = input("Include lowercase letters? (yes/no): ").lower()
numbers = input("Include numbers? (yes/no): ").lower()
special = input("Include special characters? (yes/no): ").lower()

characters = ""
name=input("Enter your name: ")
characters+=name
if uppercase == "yes":
    characters += string.ascii_uppercase

if lowercase == "yes":
    characters += string.ascii_lowercase

if numbers == "yes":
    characters += string.digits

if special == "yes":
    characters += string.punctuation

if not characters:
    print("Please select at least one character type!")

elif length < 1:
    print("Password length must be at least 1!")


else:
    password = ''.join(
        secrets.choice(characters)
        for _ in range(length)
    )


    print("\nYour Generated Password:", password)