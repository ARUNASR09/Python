def IsPrimenumber(a):
    for i in range(2,a):
        if(a%i == 0):
            print("It is not primenumber")
            break
    else:
        print("It is primenumber")

a = int(input("Enter the number"))
IsPrimenumber(a)
    