# write a program that can make a fibonacci series and then it will give the sum of the even numbers in the series
a=0
b=1
n=int(input("Enter the number of the terms :- "))
list=[a,b]
i=2
while i<n:
    s=a+b
    list.append(s)
    a=b
    b=s
    i+=1

print("The series is :- ",list)
sum=0
j=0
while j<n:
    sum+=list[j]
    j+=2
print("The sum of the number is :- ",sum)
