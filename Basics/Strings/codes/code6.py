# write a program to take a string from the user and then redisplay the string after remove all the vowels
def remove_vowels(str):
    newstr=""
    for i in str:
        if i in "aeiou":
            pass
        else:
            newstr+=i
    return newstr
str=input("Enter the string from which you want to remove the all vowels :- ")
print("\n\nThe new string after removing all the vowels from the string is :- ",remove_vowels(str))
