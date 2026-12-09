#Write a program that create a list of random 10 integers and then create two list odd list odd list and even list that has all odd and even numbers in the list respectevly
import random
num=[]
for i in range(10):
    num.append(random.randint(0,1000))
print("The list is :- ",num)

odd=[]
even=[]
for i in num:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print("The list of the even numbers is ;- ",even)
print("The list of the odd number is :- ",odd)