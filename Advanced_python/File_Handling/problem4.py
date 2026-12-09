word="donkey"
with open("problem4.txt","r") as file:
    content=file.read()
conten_new=content.replace("donkey","#####")
with open("problem4.txt","w") as f:
    f.write(conten_new)
