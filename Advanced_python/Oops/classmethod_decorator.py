class Person:
    name="Anonymous"
    @classmethod # it takes the funtion and return a better function
    def changeName(cls,name): # cls refere to the class itself
        cls.name=name
    '''
    def changeName(sefl,name):
        self.name=name
        or Person.name=name# to change the cclass attribute
        or self.__class__.name=name# to change the cclass attribute
    '''
p1=Person()
p1.changeName("Anish Senapati")
print(p1.name)
print(Person.name)
