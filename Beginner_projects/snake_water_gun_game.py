'''
1 for Snake
0 for gun
-1 for water
'''
import random
while True:
    try:
        computer=random.choice([-1,0,1])
        your=input("Enter your choise (S for snake| G for gun | W for water | E for exit) :- ")
        if(your.lower()=="e"):
            print("Thanks for playing.")
            break
        youdict={"s":1,"g":0,"w":-1}
        youdict_reverse={1:"Snake",0:"Gun",-1:"Water"}
        you=youdict[your.lower()]
        print(f"You choose {youdict_reverse[you]} and Computer choose {youdict_reverse[computer]}")
        if(computer==you):
            print("It is a draw!!")
        elif(computer==1 and you==0):
            print("You win Computer lose!")
        elif(computer==0 and you==1):
            print("You lose Computer win!")
        elif(computer==1 and you==-1):
            print("You lose Computer win!")
        elif(computer==-1 and you==1):
            print("You win Computer lose!")
        elif(computer==-1 and you==0):
            print("You lose Computer win!")
        elif(computer==0 and you==-1):
            print("You win Computer lose!")
    except:
        print("There is some error or invalid choice ! Please try again!")
