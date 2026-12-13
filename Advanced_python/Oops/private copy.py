class Person:
    __name="Anonymous"
    def __hello(self):
        print("Hello user")
    def wellcome(self):
        self.__hello()
p1=Person()
p1.wellcome()
p1.__hello()
