# write a program using map() function to create a list of squares of numbers in the range 1 to 10
def squares(x):
    return x*x
sq_list=list(map(squares,range(1,11)))
print("The list of the squares of the first 10 numbers is :- ",sq_list)