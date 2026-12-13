class employee:  
    salary=80000 # class attribute
    lang='python'
    def getinfo(self):
        print(f'The salary of the man is {self.salary} and the langunge he knows that is {self.lang}')
    @staticmethod
    def greet():
        print("Good morning")
haryyy=employee()
haryyy.name="Harry" # object aattribute(or instance attrubute)
haryyy.lang="java"
print(haryyy.name,haryyy.salary,haryyy.lang)
haryyy.getinfo() # is equal to employee.getinfo(haryy)
haryyy.greet()
