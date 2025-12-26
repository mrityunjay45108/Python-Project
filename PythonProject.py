import random
import string

def generate_password(length=12):
    # Define the characters to choose from
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Randomly pick characters and join them
    password = ''.join(random.choice(characters) for i in range(length))
    
    return password

# Usage
num_chars = int(input("How many characters should the password be? "))
print(f"Your new password is: {generate_password(num_chars)}")