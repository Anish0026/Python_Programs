class employee:  
    salary=80000 # class attribute
    lang='python'
    def getinfo(self):
        print(f'The salary of the man is {self.salary} and the langunge he knows that is {self.lang}')
    @staticmethod
    def greet():
        print("Good morning")

    def __init__(self,name,salary,lang): # dunder method which is called automatically
        self.name=name
        self.salary=salary
        self.lang=lang
        print("I am crating an objrct")
haryyy=employee("Harry",13000,"javascript")
print(haryyy.name,haryyy.salary,haryyy.lang)