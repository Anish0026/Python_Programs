from functools import reduce
#map example
l=[1,2,3,4,5]
square=lambda x:x*x
sqlist=list(map(square,l))
print(sqlist)
#filter example
def even(n):
    if n%2==0:
        return True
    return False
k=list(filter(even,l))
print(k)
#reduce example
def sum(a,b):
    return a+b
sum_list=reduce(sum,l)
print(sum_list)
