#Modifying the existing key-value pair
student_info={
    "name":"Anish Senapti",
    "age":21,
    "branch":"computer science"
}
student_info["age"]=32

#Adding a new key-value pair
student_info["graduation year"]=2028
print("The modified dictionary is :- ",student_info)
for key,value in student_info.items():
    print(key," : ",value)
