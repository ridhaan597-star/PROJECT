import math

class Circle:
    # Constructor
    def __init__(self, radius):
        self.radius = radius

    # Function to calculate area
    def area(self):
        return math.pi * self.radius * self.radius

    # Function to calculate perimeter (circumference)
    def perimeter(self):
        return 2 * math.pi * self.radius

# Take input from the user
radius = float(input("Enter the radius: "))

# Create object
c = Circle(radius)

# Display results
print("Area =", round(c.area(), 2))
print("Perimeter =", round(c.perimeter(), 2))