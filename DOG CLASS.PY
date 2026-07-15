class Dog:
    animal = "Dog"

    def __init__(self, breed, colour):
        self.breed = breed
        self.colour = colour

    def display(self):
        print(self.animal, self.breed, self.colour)

d1 = Dog("Labrador", "Golden")
d2 = Dog("Pug", "Black")

d1.display()
d2.display()