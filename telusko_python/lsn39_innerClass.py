class student:

    def __init__(self,name,rollno):
        self.name =name
        self.rollno= rollno
        #self.lap= self.laptop()

    def show(self):
        print(self.name,self.rollno)
        #self.lap.show()

    class laptop:
        def __init__(self):
            self.model= "HP"
            self.cpu='i5'
            self.ram = 8

        def show(self):
            print(self.model,self.cpu,self.ram)


s1 = student('Aruna',509)
s2 = student('Prasanna',567)
s1.show()
s2.show()

"""
lap1 = s1.lap
lap2 = s2.lap
print(id(lap1))
print(id(lap2))
"""

lap1 = student.laptop()
lap1.show()
lap2 = student.laptop()