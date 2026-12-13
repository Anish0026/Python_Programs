class Student:
    def __init__(self,phy,chem,math):
        self.phy=phy
        self.chem=chem
        self.math=math

    @property
    def percentage(self):
        return str((self.phy+self.chem+self.math)/3)+"%"

s1=Student(98,97,99)
print("The perentage of the student :",s1.percentage)
s1.phy=86
print("The percentage of the student:",s1.percentage)
