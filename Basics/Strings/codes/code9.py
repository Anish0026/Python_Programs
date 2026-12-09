# a program that counts the occurrences of the character in a string
def count_ch(str,c):
    count=0
    for i in str:
        if i.lower() ==c :
            count+=1
    return count
str=input("Enter the String :- ")
ch=input("Enter the character that you want to count in the string :- ")
print(f"The occurrences of the character {ch} in the string is :- ",count_ch(str,ch))
