def person(name,*data):
    print(name)
    print(data)

def person1(name,**data):
    print(name)
    print(data)
    #print key, value pair
    for i,j in data.items():
        print(i,j)

person('aruna',25,'hyderbad',1313131313)
person1('aruna',age=25,city='hyderbad',mob=1313131313)