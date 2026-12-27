pos=-1

def search(list,n):
    i =0
    while i < len(list):
        if list[i] == n :
            globals()['pos']=i;
            return True;
        i+=1

    return False

def search1(list,n):
    i =0
    for i in list:
        if n == i:
            globals()['pos']=list.index(i);
            return True;

    return False

arr = [2,5,6,3,4,8,9,11,12]
n = int(input("Enter the number to be search "))

if search1(arr,n):
    print("Found",pos)
else:
    print("Not Found" )    

#below code without functions

