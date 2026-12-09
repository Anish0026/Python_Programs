# a program that counts the occurrences of the character in a string user should give the give the location from where he or she want to search
def count_ch(str,c,beg=0):
    count=0
    index=beg
    while index< len(str):
        if str[index].lower() ==c :
            count+=1
        index+=1
    return count
str=input("Enter the string :- ")
ch=input("Enter the character that you want to count in the string :- ")
print(f"The occurrences of the character {ch} in the string from beginning to end is :- ",count_ch(str,ch))
loc=int(input("Enter the location from where you want to search the character :- "))
print(f"The occurrences of the character {ch} in the string from {loc} to end is :- ",count_ch(str,ch,loc))
