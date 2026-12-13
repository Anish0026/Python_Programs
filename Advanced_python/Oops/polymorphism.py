# the usage of the dunder function
class complex:
    def __init__(self,real,img):
        self.real=real
        self.img=img
    def showNumber(self):
        print(f"{self.real}i + {self.img}j")
    def __add__(self,num2): # __add__ the dunder function
        newreal=self.real+num2.real
        newimg=self.img+num2.img
        return complex(newreal,newimg)
    def __sub__(self,num2): # __sub__ the dunder function
        newreal=self.real-num2.real
        newimg=self.img-num2.img
        return complex(newreal,newimg)
num1=complex(2,6)
print("The first complex number:",end=" ")
num1.showNumber()
num2=complex(4,7)
print("The second complex number:",end=" ")
num2.showNumber()
num3=num1+num2
print("The sum of the complex numbers is :",end=" ")
num3.showNumber()
num4=num2-num1
print("The subtraction of the complex numbers is :",end=" ")
num4.showNumber()
