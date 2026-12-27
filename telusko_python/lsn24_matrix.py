from numpy import *

arr1 = array([
    [4,5,6],
    [1,2,3]
]

)

#ndim will give dimensions of the array
print(arr1.ndim)

#shape will give number of rows and columns
print(arr1.shape)

#shape will give number of rows and columns
print(arr1.size)

#to create multi dimensional to single dimension
arr2 =arr1.flatten()
print(arr2)

#to create single dimensional to multi dimension

arr1 = array([
    [1,2,3,4,5,6],
    [7,8,9,11,12,14]
]

)

arr2 =arr1.reshape(2,2,3)
print(arr2)

#matrix operations
arr1 = array([
    [1,2,3,4],
    [7,8,9,11]
]

)

m = matrix(arr1)

m = matrix('1,2,3;6,4,5;1,6,7')

print(m)
print(diagonal(m))

print(m.min())
print(m.max())

m1 = matrix('1,2,3;6,4,5;1,6,7')
m2 = matrix('1,2,3;6,8,5;2,6,7')
m3 = m1+m2
m3 = m1*m2
print(m3)
