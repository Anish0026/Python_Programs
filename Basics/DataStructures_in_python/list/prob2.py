# make a program using filtre function to a list of square numbers from 1 to 10. then use for in constrct to sum the elements of the list generated
def s(x):
    return (x**2)
l=[]
l=list(filter(s,range(1,11)))
print("The list of the square number in the range between 1 to 10 is :- ",l)
sum=0
for i in l:
    sum+=i
print("The sum of the number in the list is :- ",sum)
