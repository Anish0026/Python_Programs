words=["donkey","ganda","bad"]

with open("problem4.txt","r") as file:
    content=file.read()
for word in words:
    conten_new=content.replace(word,"#"*len(word))
with open("problem4.txt","w") as f:
    f.write(conten_new)
