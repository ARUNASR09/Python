num = [10,12,15,15,17]
print(num)
print(num[2:])
print(num[-5:1])
print(num[-5:0])

#append will insert the value at the end of the list.
num.append(33)
print(num)
#[10, 12, 15, 15, 17, 33]

#count will count the number of times the occurance of the value provided.
print(num.count(33))
#1

#insert will insert the value into the list at the given index.
num.insert(1,36)
print(num)
#[10, 36, 12, 15, 15, 17, 33]

#remove will provided value from the list
num.remove(36)
print(num)
#[10, 12, 15, 15, 17, 33]

#when try to remove number which does not exists it gives error
#num.remove(36)
#print(num)
#ValueError: list.remove(x): x not in list

#pop will remove value based on the index. When no index is provided, the last value is removed.
num.pop(3)
print(num)
#[10, 12, 15, 17, 33]

#del will remove the range of index values provided
del num[3:5]
print(num)
#[10, 12, 15]

#extend will allow to add multiple values to the list
num.extend([25,17,19,18])
print(num)
#[10, 12, 15, 25, 17, 19, 18]

#list are mutable
num[0:2] = [99,100]
print(num)
#[99, 100, 15, 25, 17, 19, 18]

#reverse will print the values in the reverse order
num.reverse()
print(num)
#[18, 19, 17, 25, 15, 100, 99]

#sort is used to sort the values in ascending/descending order
num.sort()
print(num)
#[15, 17, 18, 19, 25, 99, 100]
num.sort(reverse=True)
print(num)
#[100, 99, 25, 19, 18, 17, 15]

#sum only can applied to list of integers/floats values
print(min(num),max(num),sum(num))
#15 100 293

num = [10,12,15,15,17]
names = ['Aruna','suman','krithik']
print(names)
mix = ['Aruna',44,12000.0,'black']
print(mix)
#Combines two lists into single list
mix = names+num
print(mix)

#['Aruna', 'suman', 'krithik', 10, 12, 15, 15, 17]
#list of two list
mix = [names,num]
print(mix)
#[['Aruna', 'suman', 'krithik'], [10, 12, 15, 15, 17]]
print(mix[0],"length of mix " + str(len(mix)))
#['Aruna', 'suman', 'krithik'] length of mix 2

a = [33,76,24,56]
b = ['navin','kiran','harsh']
print((a[:2]+b[1:])[-3])
#76 is answer, list = [33,76,'kiran','harsh']