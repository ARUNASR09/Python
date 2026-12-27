from functools import reduce
def is_even(n):
    return(n%2==0)

        
nums = [3,2,6,8,4,6,2,9]
#filter will work where clause , 
evens = list(filter(lambda n:n%2==0,nums))

#map is like transformation
doubles = list(map(lambda n:n+2,evens))
print(evens,doubles)


#reduce is like aghragator
agg = reduce(lambda x,y:x+y,nums)
print(agg)