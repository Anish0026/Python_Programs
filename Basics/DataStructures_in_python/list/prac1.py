list=[10,12,13,41,57]
ev=[]
od=[]
for m in list:
    if m%2==0:
        ev.append(m)
    else:
        od.append(m)
print("The odd numbers in the list are :- ",od)
print("The even numbers in the list are :- ",ev)
