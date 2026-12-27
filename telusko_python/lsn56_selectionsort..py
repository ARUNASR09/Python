def selsort(list):
    for j in range(0,len(list)-1):
        #a=list[j]
        pos=j
        for i in range(j,len(list)-1):
            if (list[pos] > list[i+1]):
                pos=i+1
                print("value of a:",list[pos],list[j])
            
            
        a = list[pos]
        list[pos]=list[j]
        list[j]=a
        print(list,"iteration ",j )


    return list

a = [8,4,6,7,9,1]
print(len(a))
print(selsort(a))