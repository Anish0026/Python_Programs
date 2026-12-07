a,b,c=10,20,30
a=a+b
b=a-b
a=a-b
print("After swapping: a =",a,"b =",b)
b,c=c,b
print("After swapping: b =",b,"c =",c)
d=a+b+c
print("Sum of a, b and c is:",d)
e=(a+b+c)/3
print("Average of a, b and c is:",e)
if(d>(e*2)):
    print("Sum is greater than twice the average")
else:
    print("Sum is not greater than twice the average")
print("The values are :- ","a =",a,", b =",b,", c =",c,", Sum =",d,", Average =",e)
print("Their data types are :- ","a =",type(a),", b =",type(b),", c =",type(c),", Sum =",type(d),", Average =",type(e))
'''
x = 10
y = x
z = [10, 20]
a = z
b = z.copy()
x += 5
z.append(30)
print(x)
print(y)
print(a)
print(b)
print(a is z)
print(b is z)
The out put is :-
15
10
[10, 20, 30]
[10, 20]
True
False
'''
