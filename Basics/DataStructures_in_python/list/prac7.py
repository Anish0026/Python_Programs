# the funda of copy functioin
a=[10,20,30,40,50]
b=a.copy() # different memory occupied by memory
c=a #same memory occupied by the variable
a.pop(2)
print(a)
print(b)
print(c)
c=a