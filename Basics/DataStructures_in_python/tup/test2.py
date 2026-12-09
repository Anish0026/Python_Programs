import random
list=[]
for i in range(5):
    list.append(random.randint(0,200))
print("The list of 5 integers is :-",list)

tup=()
print(type(tup))
for i in range(5):
    my_tup=(random.randint(0,200),)
    tup=tup+my_tup
print("The tup of 5 integers is :-",tup)
