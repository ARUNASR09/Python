def update(x):
    print(id(x))
    x = 8
    print(id(x))
    print("x ",x)

a= 10
#pass by value means pass the value to the functions
print(id(a))
update(a)
print("a ",a)

#There is no concept of pass by value or pass by reference in python

#passing mutable
def update(lst):
    print(id(lst))
    lst[1]= 8
    print(id(lst))
    print("update lst ",lst)

lst= [10,15,20]
#pass by value means pass the value to the functions
print(id(lst))
update(lst)
print("lst ",lst)
