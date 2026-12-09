# write a program that encryipts a message by adding a key value to every character ( caesar chiper)
message=input("Enter tour text :-")
index=0
while index<len(message):
    letter=message[index]
    print(chr(ord(letter)+3),end=" ")
    index+=1