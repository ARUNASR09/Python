def factorial(num):
    a= 1
    for i in range(0,num):
        a *= (i+1);
    return(a)

def factorial1(num):
    if num <=1:
        return 1
    return(num * factorial1(num-1))


print(factorial1(7))