class demo:
    a=4
o=demo()

print(o.a)# prints the calss attrtibute because the instance attribute is not find
o.a=0 #instance attribute is set now 

print(o.a) # prints the instance attribute cause it is set
print(demo.a) # still it prints the class attribute because the object attribute is set as 09 but the class attribute is ramain same 
