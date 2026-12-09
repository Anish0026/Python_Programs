# wrp that can able to take to word and add combining them from the two individual list
list_word=[]
list1=input("Enter the words for the list1 :- ").split(" ")
list2=input("Enter the words for the list2 :- ").split(" ")
print(list1,list2)
for i in list1:
    for j in list2:
        word=i+j
        list_word.append(word)
print("The combining word for the new list is :- ", list_word)
