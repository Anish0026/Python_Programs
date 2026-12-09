# write a program that convert the strings of all uppercase chracters into string of all lower characters using map() function
def to_lowercase(str):
    return str.lower()
list1=list(map(str,input("Enter the string in to upper case :- ").split()))
list2=list(map(to_lowercase,list1))
print("The list of the lowercase :- "," ".join(list2))