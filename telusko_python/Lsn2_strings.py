# the below statement will not work as interpreter/compiler assumes that navin is non declared variable which is not assigned with any value 
#print(navin)
#now compiler assumes it will be string literal
print('navin')

#
num = 5
print(num)

#
print('lets welcome')


# un equal number of quotes/unterminated string
#print('let's welcome')


#now it works 
print("let's welcome")


#It fails at s but to make it work we need to include \. Blackslash will cancel characters
#print('let's "welcome"')


print('let\'s "welcome"')

#if we need to print any word multiple times use multiplication operator(*)
print('hello ' * 10)
#ans : hello hello hello hello hello hello hello hello hello hello 

print('C:\\users\\nanoi')
print('C:/users/nanoi')

#what happens if I seperate the two words in quotes
print('hello' 'world')

name = 'hello'
#below is invalid syntax
#print(name 'world')

name = 'hello'
#use + operator to add string literal to the variable
print(name +'world')

#world can be represented in an array of index from 0-4 . also with negative index of backwards -1 -> -5.
#It will give index error when trying to access out of range
print(name[-1]+name[-5])

#slicing of string ,start position  ,end position+1 will retrieve from 2to4, 
#when start and end positions omitted,it will default to zero for start and  length of string + 1 for end
print(name[2:5] + '     ' + name [0:2])

#TypeError: 'str' object does not support item assignment
#name[0:2]='HE'
#print(name)

text = 'My name is aruna reddy.\nWelcome to python world'
print(text)

text = """My name is aruna reddy.
Welcome to python world"""
print(text)

#string[start:stop:step] when -6 is provided , it will be evaluated to postive index which is 1. 
# because we can step from 1 to 0 it will be blank
name = 'telusko'
print(name[-6:0])

print(name[-6:-4:1])