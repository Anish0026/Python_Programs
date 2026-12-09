# 1 type
a={1,2,3,4,5}
b={3,4,5,6,7}
intersection=(a&b)
print("The intersection of this two sets is :-",intersection)

# 2 type
a={1,2,3,4,5}
b={3,4,5,6,7}
print("common:-",a.intersection(b))

# 3 type
l=[]
for i in a:
    if i in b:
        l.append(i)
print("common :-",set(l))
