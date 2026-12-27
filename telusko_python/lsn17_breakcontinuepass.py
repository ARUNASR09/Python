availablecandies = 10
x = int(input("How many candies you want"))

i = 1
while i <= x:
    if (i>availablecandies) :
        print("Out of Stock")
        break
    print("candy")
    i+=1
print("Bye")

for i in range(1,101,1):
   if(i%2 == 0):
    pass #pass is used to develop the code later 
         #and skip the code implementation 
   else:
    print(i)        

for i in range(1,101,1):
    if(i%3==0 | i%5==0 | i%2==0):
        continue

    print(i)        

def add(a,b):
    pass