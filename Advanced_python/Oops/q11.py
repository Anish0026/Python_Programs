class employ:
    def __init__(self,role,dept,sal):
        self.role=role
        self.dept=dept
        self.sal=sal

    def show(self):
        print("role :- ",self.role)
        print("dept :- ",self.dept)
        print("salary :- ",self.sal)

class engineer(employ):
    def __init__(self,name,age):
        self.name=name
        self.age=age
        super().__init__("Engineer","IT",3473846)


em1=employ("manager","supervise",34000)
em1.show()

eng1=engineer("Ellonmask",40)
eng1.show()