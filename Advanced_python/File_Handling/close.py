# this program basically shows how the file is closed by the program and and access it after close the file
file=open("close.txt","w")
print("The name of the file is :- ",file.name)
print(file)
print("Is the file is closed :-",file.closed)
print("File is now being closed .. you can't access the file.")
file.close()
print("Is the file is closed :- ",file.closed)
print(file.read())
