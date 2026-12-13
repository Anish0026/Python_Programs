class order:
    def __init__(self,item,price):
        self.item=item
        self.price=price

    def __gt__(self,ord2):#__gt__ the greatrer than dunder function
        return self.price>ord2.price



ord1=order("chips",40)
ord2=order("kurkure",90)

print(ord2 > ord1)
