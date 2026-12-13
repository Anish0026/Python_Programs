# the usage of the del keyword
class Student:
    def __init__(self,name):
        self.name=name

s1=Student("Anish")
print("Before deleting the object, the name is :- ",s1.name)
del s1
print("After deleting the object :- ")
print(s1.name)
