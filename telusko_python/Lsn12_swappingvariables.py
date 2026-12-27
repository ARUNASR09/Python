a = 5
b = 6
print("a: ",a)
print("b: ",b)
#print 5,6

"""a = b
b = a
print("a: ",a)
print("b: ",b)
#print 6,6
"""

c = a
a = b
b = c
print("a: ",a)
print("b: ",b)


#to save memory but we are using lot of operations
a = a+b
b = a-b
a = a-b
print("a: ",a)
print("b: ",b)

#easy way
a,b = b,a
print("a: ",a)
print("b: ",b)