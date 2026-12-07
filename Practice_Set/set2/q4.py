a,b,c=map(int,input("Enter three sides of a triangle split by spaces: ").split())
if(a+b<c or a+c<b or b+c<a):
    print("Triangle : Invalid")
else:
    print("Triangle : Valid")
    if(a==b and b==c and a==c):
        print("Type : Equilateral")
    elif(a==b or b==c or a==c):
        print("Type : Isosceles")
    else:
        print("Type : Scalene")
if(a**2+b**2==c**2 or a**2+c**2==b**2 or b**2+c**2==a**2):
    print("Angle Classification : Right-angled triangle")
elif(a**2+b**2>c**2 or a**2+c**2>b**2 or b**2+c**2>a**2):
    print("Angle Classification : Acute-angled triangle")
else:
    print("Angle Classification : Obtuse-angled triangle")
