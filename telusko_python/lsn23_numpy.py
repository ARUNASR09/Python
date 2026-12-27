from numpy import * #import numpy as np 

arr = array([1,34,5,6,2.0])

print(arr.dtype)
print(arr)

#to specigy the type of the array
arr = array([1,34,5,6,2],int)
for a in arr:
    print(a)

#there are six ways to create arryay : array(),
# linspace(),logspace(),arange(),zeros(),ones()

#below code  0-15 is range is divided into 16 parts.
#default is 50 parts when skipped
arr = linspace(0,15,16)
print(arr)

#below code creates an array with increment of 2.
arr = arange(1,15,2)
print(arr)


#below code creates an array with log to the power of 10 raise to 1 to 10raise to 40.
arr = logspace(1,40,5)
print('%.2f' %arr[0])


#to create an array of size with all zeros
arr = zeros(5,int)
print(arr)

#to create an array of size with all one
arr = ones(5,int)
print(arr)

arr = array([1,2,3,4,5])
arr = arr + 5
print(arr)

arr1 = array([1,2,3,4,5])
arr2 = array([6,1,9,4,5])
arr3 = arr1 + arr2
print(arr)
print(sqrt(arr1))
print(min(arr1))
print(sort(arr2))
print(concatenate([arr1,arr2]))


arr1 = array([1,2,3,4,5])
arr2 = arr1
print(id(arr1))
print(id(arr2))

#to create an different address for same array, use view
arr1 = array([1,2,3,4,5])
arr2 = arr1.view()
print(id(arr1))
print(id(arr2))

#shallow copy & deep copy

#shallow copy, arr1 and arr2 are linked each other
arr1 = array([1,2,3,4,5])
arr2 = arr1.view()
arr1[1] = 7
print(arr1)
print(arr2)
print(id(arr1))
print(id(arr2))

#deep copy, arr1 and arr2 are not linked to each other
arr1 = array([1,2,3,4,5])
arr2 = arr1.copy()
arr1[1] = 7
print(arr1)
print(arr2)
print(id(arr1))
print(id(arr2))