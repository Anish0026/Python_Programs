#single level inheritance
class Car:
    @staticmethod
    def start():
        print("The car is started .....")
    @staticmethod
    def stop():
        print("The car is stopped")
class toyatocar(Car):
    def __init__(self,name):
        self.name=name
car1=toyatocar("Fortuner")
print(car1.name)
car1.start()
car1.stop()

# multilevel inheritance
class Car:
    @staticmethod
    def start():
        print("The car is started .....")
    @staticmethod
    def stop():
        print("The car is stopped")

class toyatocar(Car):
    def __init__(self,brand):
        self.brand=brand
class fortuner(toyatocar):
    def __intit__(self,type):
        self.type=type

car1=fortuner("disel")
print("The type of the car is :",car1.brand)
car1.start()
car1.stop()

# multiple inheritance
class A:
    varA="wellcome to the A class"
class B:
    varB="wellcome to the class B"
class C(A,B):
    varC="wellcome to the class C"
ob=C()
print(ob.varC)
print(ob.varB)
print(ob.varA)
