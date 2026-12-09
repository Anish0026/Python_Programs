# write a program that is used to find the max value in the list using reduce function
import functools
def max_ele(list):
    return x>y
num=list(map(int,input("Enter the valuesof the list :- ").split()))
print("The largest number of the list is :- ",functools.reduce(max,num))