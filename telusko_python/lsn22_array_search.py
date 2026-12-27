from array import *
arr = array('i',[])

n = int(input("Enter the number of the elements: "))

for i in range(n):
    x = int(input("Enter the values"))
    arr.append(x)

print(arr)

a = int(input("Enter the value to be search"))
for i in arr:
    if(i == a):
        print("found",arr.index(i))
        break;
else:
    print("not found")