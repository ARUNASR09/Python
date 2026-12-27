#types of polymorphism
#duck typing
#operator overloading
#method overloading
#method overriding

#duck typing

class PyCharm:
    def execute(self):
        print("compiling")
        print("Running")

class MyEditor:
    def execute(self):
        print("spell check")
        print("convention check")
        print("compiling")
        print("Running")

class Laptop:
    def code(self,ide):
        ide.execute()

ide = MyEditor()
lap1 =Laptop()
lap1.code(ide)

