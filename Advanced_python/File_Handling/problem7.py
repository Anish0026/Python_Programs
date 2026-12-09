with open("problem6.txt") as f:
    lines=f.readlines()
print("The contents of the file :- ")
for i in lines:
    print(i)
line_no=1
for line in lines:
    if "python"in line:
        print(f"\npython is present in the file in the line no :-  {line_no}")
        break
    line_no+=1
else:
    print(f"python is not present in the file ")

