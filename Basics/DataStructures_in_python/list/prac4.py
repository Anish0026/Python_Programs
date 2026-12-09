# count the numer of any specific element in the list
list=[10,50,30,30,40,30,50,10]
print(list)
n=int(input("Enter the number you want to know how many time it is present in the list:-"))
oc=0
for i in list:
    if n==i:
        oc+=1
print(f"{n} occurs in the list :- ",oc,"time.")

# by the count function
print(f"{n} occurs in the list :- ",list.count(n),"time.")
