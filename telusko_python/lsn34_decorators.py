def div(a,b):
    print(a/b)

#A decorator in Python is a function that adds extra functionality to another function 
# without modifying its original code. 
def smart_div(func):
    def inner(a,b):
        if(a<b):
            a,b =b,a
        return func(a,b)
    return inner

div1 =smart_div(div)
div1(2,4)

def mydec(func):
    def wrapper(a,b):
        print("start")
        res = func(a,b)
        print("end")
        return res
    return wrapper

@mydec
def add(a,b):
    return(a+b)

print(add(10,20))