class student:
    # default constructor
    def __init__(self):
        pass

    # parameterized constructor

    def __init__(self,fullname,marks): #self is the reference for the object we create

        print("creating the self in this function and adding new student to the database.....")
        self.name=fullname
        self.marks=marks

s1=student("anish",34.85)
print(f"name: {s1.name} | marks: {s1.marks}") #anish
