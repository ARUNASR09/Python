from array import *

vals = array('i',[5,9,2,4,1])

print(vals)

#bufferinfo gives the address and size of the array
print(vals.buffer_info())

print(vals.typecode)

vals.reverse()

print(vals)

for u in range(len(vals)):
    print(vals[u])


for u in vals:
    print(u)

#copy
newarr = array(vals.typecode,(a for a in vals))
for u in newarr:
    print(u)


vals = array('u',['a','e','i'])

for u in vals:
    print(u)