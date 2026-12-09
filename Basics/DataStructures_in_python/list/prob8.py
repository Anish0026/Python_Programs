# Write a program to create a list in a given range and given steps also . reveres the list and print the values
num_list=[]
m=int(input("Enter the starting range of the list :- "))
n=int(input("Ener the last range of the list :- "))
o=int(input("Enter the steps please :- "))
for i in range(m,n,o):
    num_list.append(i)
print("The new created lis is :- ",num_list)
num_list.reverse()
print("the reverse list is :- ",num_list)