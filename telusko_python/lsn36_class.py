class family:

    def __init__(self):
        print("In Family")
        self.gender = "Male"
        self.age = 24

    def updateM(self):
        self.gender = "Male"

    def updateF(self):
        self.gender = "Female"

    def compare(self,other):
        if(self.age == other.age):
            return True
        else:
            return False

    def config(self):
        print("Welcome to the family",self.gender,self.age)

class computer:
    pass

fam1 = family()
fam2 = family()
fam1.gender = "Female"
fam1.age = 20
if fam1.compare(fam2):
    print("They are same")
else:
    print("They are different")



fam1.config()

fam2.config()
a =5
print(a.bit_length())

c1 = computer()
print(id(c1))