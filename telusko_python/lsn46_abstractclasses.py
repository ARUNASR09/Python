#Method which is decorated with @abstractmethod and 
# does not have any definition.
#Python Don't support Abstract class, 
# So we have ABC(abstract Base Classes) Module, 
# so we can use here to achieve abstract classes.
#  And will see what is abstract class  and why 
# we need it. An abstract class can be considered as a pattern 
# for other classes. A class which contains one or more 
# abstract methods is called an abstract class. 
# An abstract method is a method that has a 
# declaration but does not have an implementation.
from abc import ABC,abstractmethod

#a class with one or more abstract method is called abstract class 

class A(ABC):
    @abstractmethod
    def show(self):
        pass

class laptop(A):
    def show(self):
        print("in laptop")

class whiteboard(A):
    def write(self):
        print("In writing")

class programmer:
    def work(self,obj):
        print("solve issues/bugs")
        obj.show()

#a= laptop()
a= whiteboard()
b = programmer()
b.work(a)
a.show()