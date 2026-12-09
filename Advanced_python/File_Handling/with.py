# this program show how we can use the with as key word in the file handling
with open("with.txt") as file:
    print("It prints the line of the file by the with and as key word\n")
    for i in file:
        print(i)
print("is the file is automatically closed :- ",file.closed)