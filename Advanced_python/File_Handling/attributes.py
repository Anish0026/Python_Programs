#this program is used to show the attributes of any file
file=open("attributes.txt","r")
print("Name of the file :- ",file.name)
print("Is the file is closed :- ",file.closed)
print("The moded of the file :- ",file.mode)
file.close()