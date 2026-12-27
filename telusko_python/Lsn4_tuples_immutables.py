#if only one element is defined in tuple , type is int
a = (12)
print(type(a))
#<class 'int'>

#if only one element is defined in tuple , type is int so add "," to define it as tuple
a = (12,)
print(type(a))
#<class 'tuple'>

a = (12,45,23,565,12)
print(a)
print(type(a))
#<class 'tuple'>


print(min(a),max(a),sum(a),len(a))
#12 565 657 5

print(a[4])
#12

#tuples are immutables. only supports functions are count and index
#a[4]='6'
#TypeError: 'tuple' object does not support item assignment

#unpacking of sequences  
tupA = (2,'aruna',65.0)
num,name,num1 = tupA
print(num,name,num1)
#2 aruna 65.0

#num,name,num1,num2 = tupA # tupA has only 4 values but we are expecting 4 assignments
#ValueError: not enough values to unpack (expected 4, got 3)

tupB = (2,'aruna',[12,45,65,676,78])
#tupB[0]=3
#TypeError: 'tuple' object does not support item assignment
#tupB[2]=[1,2,3,4,5,6]
#TypeError: 'tuple' object does not support item assignment
tupB[2][0] = 1
print(tupB)
#(2, 'aruna', [1, 45, 65, 676, 78])

tup = (50, 70, 90)
x = tup[0] # 50
y = tup[2] # 90
print(x + y) # 50 + 90 = 140