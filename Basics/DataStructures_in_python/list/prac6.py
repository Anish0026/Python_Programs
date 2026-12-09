list=[7,1,9,5,4,10,3]
max=0
min=999
for i in list:
    if i >max:
        max=i
    elif i<min:
        min=i
avg=sum(list)/len(list)
print("The max in the list :- ",max)
print("The min in the list :- ",min)
print("The avg of the list element is :- ",avg)
        
