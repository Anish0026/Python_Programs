# creating only class
class student:
    name='Anish senapati'
s1=student()
print(s1.name)
print(s1)

# create a single class and use it with multiple instance

class car:
    color='blue'
    brand='mercedes'
car1=car()
print(car1.color)
print(car1.brand)

class student:
    def __init__(self,fullname):
        self.name=fullname
s3=student('rita')
print(s3.name)

