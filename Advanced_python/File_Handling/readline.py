# show how to print the line of a file
file=open("readline.txt")
print("It prints the first line of the file :- ")
line1=file.readline()
print(line1)
print("It prints the remaining lines of the file :- ")
print(file.readlines())
file.close()
