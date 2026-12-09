# wrp that print the index of the search value in the list , if the value is present in the multiple position in the list the code should print alll the indices and then count the number of the occurance of the number in the list

l=[]
while(1):
    m=int(input("Enter number to append in the list (-1 for exit):- "))
    if m==-1:
        break
    else:
        l.append(m)
print("The list of the number you give :- ",l)
k=int(input("Enter the number you want to search in the lits and wnat to get the index of the corresponding value :- "))
if k in l:
    for i in range(len(l)):
        if l[i]==k:
            print("The value is in the index :- ",i)
    print("The occurance of the digit in the list is :- ",l.count(k))
else:
    print("The value is not present in the list")
