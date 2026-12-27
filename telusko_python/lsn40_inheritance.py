class A:
    def feature1(self):
        print("From feature1")        

    
    def feature2(self):
        print("From feature2")

class D:
    def feature6(self):
            print("From feature6")        
    
        
    def feature7(self):
            print("From feature7")
    
#single level inheritance
class B(A):
    def feature3(self):
        print("From feature3")        

    
    def feature4(self):
        print("From feature4")


#multi level inheritance
class C(B):
    def feature5(self):
        print("From feature5")

#multiple inheritance
class E(A,D):
    def feature8(self):
        print("From feature8")

c1 = C()
e1 = E()
e1.feature1();
