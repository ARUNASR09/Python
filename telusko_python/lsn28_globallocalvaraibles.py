x = 10 
print(id(x))
y = 9
def something():
    #local var x is only accessible inside this functions
    x = 15
    print("inside ",x)

def something1():
    #we can access the global variable inside function
    print("inside ",x)


def something2():
    #to change the value of  global variable inside function
    global x 
    x = 15
    print("inside ",x)
    #to use the concepts of both local and global, 
    #but that does not work, it update the global value to 9
    x = 9



def something3():
    #to use the concepts of both local and global, 
        #use concept of globals() functions, it update the global value to 9
    x = 9 
    a = globals()['x']
    print("inside ",id(a))
    print(x)
    print(a)
    globals()['x'] = 15
    print(a)

something3()
print("outside ",x)