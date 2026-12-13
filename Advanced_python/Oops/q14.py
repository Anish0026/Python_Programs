class Animal:
    pass
class Pets(Animal):
    pass
class dog(Pets):
    @staticmethod
    def bark():
        print("Bow Bow!")
pet=dog()
pet.bark()
