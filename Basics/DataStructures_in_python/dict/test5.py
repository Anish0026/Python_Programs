#Removing the item from the dictionary by del
# del student-info["branch"]
#Removing an item using the pop() method
student_info={
    "name":"Anish Senapati",
    "age":21,
    "branch":"computer science",
    "graduation yrar":"2028"

}
del_ele=student_info.pop("age")
print(student_info)
print(del_ele)