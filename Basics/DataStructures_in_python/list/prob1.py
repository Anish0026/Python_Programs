# crate a prgram that can take make a list of number from 2 to 22 whether the number in the range is divisble by 2 or 4 
l=[]
for i in range(2,22):
    if i%2==0 or 2%4==0:
        l.append(i)
print("The list of the number in the range 2 to 22 which are divisble by 2 and 4 is :- ",l)

# we can also make this filter function
def h(x):
    if x%2==0 or x%4==0:
        return 1
k=list(filter(h,range(2,22)))
print("The list is :- ",k)