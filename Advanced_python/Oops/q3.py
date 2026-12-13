class programmer:
    company='Microsoft'
    def __init__(self,name,salary,pincode):
        self.name=name
        self.salary=salary
        self.pincode=pincode

p=programmer("Anish",1200000,711401)
print(p.name,p.salary,p.pincode)
r=programmer("Rita",1600000,717401)
print(r.name,r.salary,r.pincode)