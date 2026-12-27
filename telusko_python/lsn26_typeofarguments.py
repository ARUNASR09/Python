#formal arguments
def add(a,b):
    return(a+b)

#accept one variable, *b means it will have many variable
def sum(a,*b):
    for i in b:
        a = a+i
    return(a)

#*b means it will have many variable
def sum1(*b):
    c= 0
    for i in b:
        c = c+i
    return(c)

def person(name,age=18):
    print(name)
    print(age-1)

#actual arguments - position,keyword,default,variable length

#by position
person('aruna',25)

#by keywords
person(age=25,name='aruna')

#by default
person('aruna')


#by variable length arguments
print(add(5,6))
print(sum1(5,6,5))