class student:
    grade = 10
    print("hi i am a student of grade: ",grade)
s1 = student()

class vehical:
    def __init__(self,max_speed,milage):
        self.max_speed=max_speed
        self.milage=milage
car1= vehical(250,15)
print(car1.max_speed)
print(car1.milage)