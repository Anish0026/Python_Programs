class Car:
    def __intit__(self,type):
        self.type=type
    @staticmethod
    def start():
        print("The car is started .....")
    @staticmethod
    def stop():
        print("The car is stopped")
class toyatocar(Car):
    def __init__(self,name,type):
        self.name=name
        super().__intit__(type)
        super().start()
car1=toyatocar("Fortuner","disel")
print("The brand name of the car is :",car1.name)
print("The fuel type of the car is :",car1.type)
