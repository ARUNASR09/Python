x = 10 
print(type(x))
pi =3.14
print(type(pi))
#complex number 
a = 6+3j
print(type(a))
a=2
b= 3
c= complex(a,b)
print(c)
#(2+3j)

#converts float to int. When float is converted to int, it will loose its precision
k = int(pi)
print(type(k))
#conerts int to float 
d = float(k)
a,b = 3,2
#bool has true(1) and false(0)
greater = a<b
print(greater)
k = int(greater)
result =None
print(result)
l =[1,2,3,4,5]
print(type(l))
t =(1,2,3,4,5)
print(type(t))
s ={1,2,3,4,5}
print(type(s)) 
r= range(10)
print(type(r))

print(r)
#range(0, 10)

print(list(r))

#include 10, so given 11, step of 2 for every 2
print(list(range(2,11,2)))