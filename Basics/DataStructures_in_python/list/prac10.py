# the program is going to get the sum of the all element in the list
list=[10,20,30,40,50]
print("The sum of the all elemnt in the list is :- ",sum(list))
#1.
sum=0
for i in range(0,len(list)):
    sum=sum+list[i]

print("By the loop we also get the sum of the elements of the list thst will be :- ",sum)
#2.
s=0
for i in list:
    s+=i
print("By the loop we also get the sum of the elements of the list thst will be :- ",s)
