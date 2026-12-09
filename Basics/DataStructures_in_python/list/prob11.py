# write a program that is used to pass a list to a function then scales the each element with the factor of 10 then print the values at different stages that changes to show that changes made to one list is atomatically reflected in the other list 
def change(list1):
    for i in range(len(list1)):
        list1[i]=list1[i]*10
    print("After change in the list in the function  the list is :- ",list1)
list1=list(map(int,input("Enter the values of the list :- ").split()))
print("Before changes the values of the list is :- ",list1)
change(list1)
print("The list after change :- ",list1)