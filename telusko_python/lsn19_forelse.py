#the below code will print "not found" for every iteration
# till the if condition met. if condition break loop 
# of the iteration
nums = [12,14,18,20,26]
for i in nums:
    if i%5 ==0:
        print(i)
        break
    else:
        print("not found")

#the below code will print "not found" only once 
# if none of them met condition. 

nums = [12,14,18,21,26]

for i in nums:
    if i%5 ==0:
        print(i)
        break
else:
    print("not found")