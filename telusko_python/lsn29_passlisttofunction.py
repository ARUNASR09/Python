def count_odd_even(lst):
    odd,even = 0,0
    for i in lst:
        if(i%2 ==0):
            even+=1
        else:
            odd+=1
    return odd,even

def count_namelen(lst):
    lst1=[]
    for i in lst:
        if (len(i) >5):
            print(i)
            lst1.append(i)

    return lst1,len(lst1)

def fibonacciseries(num):
    lst=[]
    if(num <=0):
        print("Enter the number greater than zero")
    elif(num==1):
        lst=[0]
    else:
        lst=[0,1]
        for i in range(2,num):
            lst.append(lst[i-2]+lst[i-1])
    return lst


lst = [14,5,3,2,1,4,6,7,8,9,11,12,13]
odd,even=count_odd_even(lst)
print("odd : {} and even: {}".format(odd,even))

x=int(input("Enter the size of the list"))
lst1=[]
for i in range(0,x):
    lst1.append(input("Enter the name " ))
    print(lst1)
print(count_namelen(lst1))

print(fibonacciseries(-7))
