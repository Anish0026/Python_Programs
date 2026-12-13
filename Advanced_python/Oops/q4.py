class calculator:
    def __init__(self,n):
        self.n=n
    def sqr(self):
        print("The square of the number is :- ",self.n*self.n)
    def cube(self):
        print("The cube of the number is :- ",self.n**3)
    def sqrt(self):
        print("The square root of the number is :- ",self.n**0.5)
    @staticmethod
    def greet():
        print("Hallow there!!!!!!!")
n=int(input("Enter the number to opearate mathametical formulae :- "))
a=calculator(n)
a.sqr()
a.cube()
a.sqrt()
a.greet()
