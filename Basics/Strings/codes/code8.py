# write a funcyion that evalute the rfind function
def rfind(str,c):
    index=len(str)-1
    while index>=0:
        if str[index]==c:
            return index

        index-=1
    return -1
str=input("Enter the string :- ")
c=input("Enter the searching character :- ")
if rfind(str,c)==-1:
    print("The searching object is not found in the string")
else:
    print("The searching objectis find in the position :-",rfind(str,c))