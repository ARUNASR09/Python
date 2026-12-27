#Constructors : when class B is called, it tries to find the constructor of B. 
#if it is not defined then it will find the constructor of A
class A:
    def __init__(self):
        print("in A constructor")
    
    def feature1(self):
        print("From feature1-A")        

    
    def feature2(self):
        print("From feature2")

class D:
    def __init__(self):
        print("in D constructor")
    
    def feature1(self):
        print("From feature1 -D")        

    
    def feature6(self):
        print("From feature6")
    
#single level inheritance
class B(A):
    def __init__(self):
        super().__init__() #to call the parent constructor
        print("in  B constructor")

    def feature3(self):
        print("From feature3")        

    
    def feature4(self):
        print("From feature4")

class C(A,D):
    def __init__(self):
        super().__init__() #MRO(Method reslution order) we have two classes, it prefers left to right. 
        print("in C constructor")

    def feat(self):
        super().feature2()

a1 = C()
a1.feature1()
a1.feat()