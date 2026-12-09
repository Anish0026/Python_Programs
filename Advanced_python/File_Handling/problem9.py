with open("problem6.txt") as f:
    content1=f.read()
with open("prob7.txt") as f:
    content2=f.read()
if content1==content2:
    print("Yes these files are indentical")
else:
    print("no these files are no indentical")
