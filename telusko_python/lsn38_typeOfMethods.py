class student:

    schoolName='Nano tech school'
    def __init__(self,m1,m2,m3):
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3

    #instant methods :accessors and mutators
    def avg(self):
        return((self.m1+self.m2+self.m3)/3)

    #get will only retrieve values called accessors
    def getM1(self):
        return self.m1

    #set will change the values called mutators
    def setM1(self,value):
        self.m1 = value

    @classmethod
    def getSchool(cls):
        return cls.schoolName

    @staticmethod
    def info():
        print("This is student class")

s1 = student(12,13,14)
s2 = student(42,43,44)
print(s1.avg())
print(student.getSchool())
student.info()