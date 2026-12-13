class student:
    @staticmethod # decorator
    def print():
        print("hallo")
    def __init__(self,name):
        self.name=name

s1=student("rita")
s1.print()
print(s1.name)
