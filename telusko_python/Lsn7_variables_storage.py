a= 5
b =5
print(id(a))
#140705336095784
print(id(b))
#140705336095784
b= 6
print(id(b))
#140705336095816
#literal is object in python, if already 5 exists in memory , when we create b=5 it will use existing box , 
# it will not create an object in memory 

a = 'aruna'
print(id(a))
#2778445297776
b = 'aruna'
print(id(b))
#2778445297776
#literal is object in python, if already 5 exists in memory , when we create b=5 it will use existing box , 
# it will not create an object in memory. 
# This is called string interning which works for only small word 

"""== → compares the value
is → compares whether they are the same object
id() → returns the object's identity"""

a ="My fav my col is black"
print(id(a))
b ="My fav my col is black"
print(id(b))