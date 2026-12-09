#Accessing the items of the dictionary
student_info={
    "name":"Anish Senapati",
    "age":21,
    "branch":"computer science",
    "graduation yrar":"2028"

}
print(student_info.items())
for i in student_info.items():
    for j in i:
        print(j)
