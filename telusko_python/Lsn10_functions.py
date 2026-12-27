#using pwoershell terminal to execute the code

#to get ride of the path display in the power shell/terminal use "function prompt { "PS>" } "

def add(a,b):
    """Add two values"""
    return(a+b)


def add_sub(a,b):
    """Add two values"""
    return(a+b,a-b)

def greet():
    print("Hello")
    print("Good Morning")

res1,res2 = add_sub(3,4.12)
print(res1," ",res2)
greet()
