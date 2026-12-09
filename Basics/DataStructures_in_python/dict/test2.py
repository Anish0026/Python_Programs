# data structure by python
# data access by using square brackets
#item = dict[key]
student_info={
    "name":"Kautsav",
    "age":21,
    "branch":"computer science"
}

name=student_info["name"]
print("Name :-",name)

# Accessing th evalue using get() function
age=student_info.get("age")
print("Age of the student :- ",age)

# data structure by python with the user interaction
# data access by using square brackets
#item = dict[key]
n=input("Enter the name of the student :- ")
a=int(input("Enter the age of the student :- "))
b=input("Enter the branch name of the student :- ")

student_info={
    "name":n,
    "age":a,
    "branch":"b"
}
'''n=input("Enter the name of the student :- ")
a=int(input("Enter the age of the student :- "))
b=input("Enter the branch name of the student :- ")'''
name=student_info["name"]
print("Name :-",name)

# Accessing th evalue using get() function
age=student_info.get("age")
print("Age of the student :- ",age)

