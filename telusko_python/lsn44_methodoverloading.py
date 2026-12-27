
#method overloading is not supported in python like other langugages(java,C++)
class student:
    def __init__(self,m1,m2):
        self.m1 = m1
        self.m2 = m2

    def sum(self,a=None,b=None,c=None):
        s=0
        if(a!=None & b!=None & c!=None):
            s=a+b+c
        if(a!=None & b!=None):
            s=a+b
        else:
            s=a
        return s

    