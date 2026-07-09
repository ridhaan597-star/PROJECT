import random
import string

# Characters to use
lowercase = string.ascii_lowercase
uppercase = string.ascii_uppercase
numbers = string.digits

# Combine all characters
all_characters = lowercase + uppercase + numbers

# Password length
length = 10

# Generate password
password = random.sample(all_characters, length)
random.shuffle(password)

# Display password

print("Random Password:", "".join(password))