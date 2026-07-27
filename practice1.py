# Parent class
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("Some sound")


# Child class
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)   
        self.breed = breed

    def speak(self):                
        print("Woof!")


dog = Dog("Buddy", "Golden Retriever")
dog.speak()                         

print(issubclass(Dog, Animal))      

class Account:
    def __init__(self, owner, pin):
        self.owner = owner
        self.__pin = pin      # Private attribute

    def set_pin(self, new_pin):
        if len(new_pin) == 4 and new_pin.isdigit():
            self.__pin = new_pin
        else:
            print("Invalid PIN")

    def __str__(self):
        return f"Account Owner: {self.owner}"


acc = Account("Alice", "1234")

print(acc)          

acc.set_pin("5678") 