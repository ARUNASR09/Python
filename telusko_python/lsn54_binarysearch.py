pos = -1
def binsearch(list,n):
    i=0
    low = 0
    high = len(list)-1
    
    while low <= high:
        i += 1
        print("iteration :",i)
        mid = (low+high)//2    
        print(low)
        print(mid)
        print(high)
        if list[mid]==n:
            globals()['pos'] ==mid
            return True
        else:
            if n > list[mid]:
                low=mid+1
            else:
                high=mid-1

    return False

list = [5,7,8,9,12,2,3,1,4]
list.sort()
print(list)
n = int(input("Enter the number to be search "))

if binsearch(list,n):
    print("Found",)
else:
    print("Not Found" )    

