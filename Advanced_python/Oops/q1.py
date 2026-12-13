class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def get_avg(self):
        sum=0
        for val in self.marks:
            sum+=val
        print(f"{self.name} your avf of marksk for the 3 sub is :- ",sum/3)

s1=student('Anish senapti',[98,99,97])
s1.get_avg()