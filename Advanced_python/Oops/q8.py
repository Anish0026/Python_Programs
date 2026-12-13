# creating the self value with the init constructor 
class student:
    name='karan'
    def __init__(self,fullname): #self is the reference for the object we create 
        print(self) #object s1
        print("creating the self in this function")
        self.name=fullname
        
s1=student("anish")
print(s1)
print(s1.name) #anish


class student:
    def __init__(self,fullname): #self is the reference for the object we create 
        print("creating the self in this function and adding new student to the database.....")
        self.name=fullname
        
s1=student("anish")
print(s1.name) #anish

s4=student('ritabrita')
print(s4.name) # ritabrita