# write a program to remove all the duplicate element from the list
num=list(map(int,input("Enter the elements of the list :- ").split()))
print("The list is :- ",num)
i=0
while i<len(num):
    n=num[i]
    for j in range(i+1,len(num)):
        val=num[j]
        if val==n:
            num.pop(j)
    i+=1
print("After removing all the duplicates the value of the list  is :- ",num)