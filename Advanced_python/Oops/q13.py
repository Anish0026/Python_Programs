class Twodvector:
    def __init__(self,i,j):
        self.i=i
        self.j=j
    def show(self):
        print(f"The 2-D vactor is {self.i}i + {self.j}j ")
class Threedvector(Twodvector):
    def __init__(self,i,j,k):
        super().__init__(i,j)
        self.k=k
    def show(self):
        print(f"The 3-D vactor is {self.i}i + {self.j}j + {self.k}k ")
ob1=Twodvector(34,59)
ob1.show()
ob2=Threedvector(327,40,28)
ob2.show()
