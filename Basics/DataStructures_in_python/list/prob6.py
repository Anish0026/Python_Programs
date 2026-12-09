# WRP to make a new list with the first alphabet of the words present in the another list
list1=input("Enter the words for the list1 :- ").split(" ")
new=[]
for i in list1:
    new.append(i[0])
print("The list of the desire word is :- ",new)