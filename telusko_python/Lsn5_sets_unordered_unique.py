
#from below result set , we can it is not ordered and sorted. But it has unique values
setA = {23,12,11,19,23}
print(setA)
#{11, 19, 12, 23}
print(type(setA))
#<class 'set'>

#WHEN WE WANT TO CREATE empty set , we cannot use {} as it is of type dictionaries
setB={}
print(type(setB))
#<class 'dict'>

#to create empty set use function set
setB = set()
print(type(setB))
print(setB)
#set()

set1 = set('abcdmnop')
set2 = set('aeioupd')

#- is difference
print(set1 - set2)
#{'m', 'c', 'n', 'b'}


#| is union
print(set1 | set2)
#{'c', 'p', 'i', 'u', 'o', 'a', 'e', 'n', 'b', 'm', 'd'}

#& is common
print(set1 & set2)
#{'o', 'a', 'd', 'p'}

#^ is not common
print(set1 ^ set2)
#{'e', 'c', 'i', 'b', 'u', 'm', 'n'}