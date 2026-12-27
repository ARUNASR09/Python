a = '5'
b = '6'
print(a+b)
#print(int.__add__(a,b))
print(str.__add__(a,b))


class student:
    def __init__(self,m1,m2):
        self.m1=m1
        self.m2=m2

    def __add__(self,other):
        m1 = self.m1+other.m1
        m2 = self.m2+other.m2
        s3 = student(m1,m2)
        return s3

    #It will print object address when below methods are not overloaded
    def __str__(self):
        return '{} {}'.format(self.m1, self.m2)

s1 = student(58,69)
s2 = student(60,65)

a = 9
print(a.__str__())
print(s1.__str__())

s3= s1+s2
print(s3.m1,s3.m2)