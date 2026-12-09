# wrp to make a list in the range 1 to 10 and then delete all the even numbers from the list and print the number 

l=[i for i in range(1,11)] # use of list comprehension
print("The list of the numbers from 1 to 10 :- ",l)
for i in l:
    if i%2==0:
        l.remove(i)
print("The list of the number from 1 to 10 without the even numbers :- ",l)