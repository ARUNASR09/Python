#type of Variables : instant ,static

class car:

    #class variables /static variables we need to call using class
    wheels = 4


    #instant variables
    def __init__(self):
        self.mil  = 10
        self.model= "BMW"

c1 = car()
c2 = car()
c1.mil =8
car.wheels = 5
print(c1.model,c1.mil,c1.wheels)
print(c2.model,c2.mil,c2.wheels)