import sys

x = int(input("Enter the number x: "))
y = int(input("Enter the number y: "))
print(x+y)

x = input("Enter the char x: ")[0]
print("X : ",x)
y = eval(input("Enter the expression: "))
print("Y: ",y)

#to get input from the command promt
#import sys argv[0] - name of the file
x = int(sys.argv[1])
y = int(sys.argv[2])
print(x+y)