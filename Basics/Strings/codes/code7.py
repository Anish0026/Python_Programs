# write a program to take a string and a char end cheak whether it is present in the stringor not .. do this solution without any builtt in function
def find_char(str,char):
    index=0
    while index < len(str):
        if str[index]==char:
            print(f"{char} found in the string in the pos :- ",index)
            return
        else:
            pass
        index+=1
str=input("Enter the string :- ")
char=input("Enert  the char you want to search in the ctring :- ")
find_char(str,char)