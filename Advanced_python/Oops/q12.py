class circle:
    def __init__(self,radius):
        self.r=radius
    def area(self):
        return 3.14*self.r**2

    def perimeter(self):
        return 2*3.14*self.r

circle=circle(21)
print(circle.area())
print(circle.perimeter())