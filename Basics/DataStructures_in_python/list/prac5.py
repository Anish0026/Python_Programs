# the various type of process to delete an elemnt from the list in python

#1.by del
print("type 1.")
list=[2,4,8]
print("Before deleting the  whole list is :- ",list)
del list
print("After deleting the whole list :- ",list)

#2. by remove 
print("type 2.")

list=[39,50,28,50]
print("Before deleting the specific element in the list is :- ",list)
list.remove(50)

print("After deleting the 50 element in the list is :- ",list)

#3.by pop
list=[29,50,60,27]

print("Before deleting the specific element by its index in the list is :- ",list)
list.pop(3)

print("After deleting the specific element in the list is :- ",list)
