def bubsort(list):
    for j in range(len(list)-1,0,-1):
        for i in range(0,j):
            if (list[i] > list[i+1]):
                a=list[i]
                list[i]=list[i+1]
                list[i+1]= a

    return list

a = [8,4,6,7,9,1]
print(len(a))
print(bubsort(a))