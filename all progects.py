import math

# Input angle in degrees
angle = float(input("Enter the angle in degrees: "))

# Convert degrees to radians
radian = math.radians(angle)

# Calculate trigonometric values
print("Sin =", math.sin(radian))
print("Cos =", math.cos(radian))
print("Tan =", math.tan(radian))
print()
import calendar

for month in calendar.month_name[1:]:
    print(month)
print()
def square_values(start, end):
    odd_squares = []
    even_squares = []

    for i in range(start, end + 1):
        square = i * i
        if square % 2 == 0:
            even_squares.append(square)
        else:
            odd_squares.append(square)

    print("Odd square values:", odd_squares)
    print("Even square values:", even_squares)

# Input
start = int(input())
end = int(input())

square_values(start, end)
print()  
def tuple_product(tup):
    product = 1
    for num in tup:
        product *= num
    return product

tup1 = (4, 3, 2, 2, -1, 18)
tup2 = (2, 4, 8, 8, 3, 2, 9)

print(tuple_product(tup1))
print(tuple_product(tup2))
print()
test_dict = {
    'Codingal': 3,
    'is': 2,
    'best': 2,
    'for': 2,
    'Coding': 1
}

print("Test Dictionary:")
print(test_dict)

key = input("Enter the value to check frequency: ")

if key in test_dict:
    print("Frequency:", test_dict[key])
else:
    print("Value not found in the dictionary.")
print()
# A
set1 = {'blue', 'green'}
set2 = {'blue', 'yellow'}

print("Symmetric Difference (A):")
print(set1.symmetric_difference(set2))

# B
set3 = {1, 2, 3, 4, 5}
set4 = {1, 5, 6, 7, 8, 9}

print("Symmetric Difference (B):")
print(set3.symmetric_difference(set4))
print()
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