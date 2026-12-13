import random
n=random.randint(1,100)
guess=0
while True:
    try:
        you=int(input("Guess a number between 1 to 100 (-1 for exit) : "))
        if(you==-1):
            print("Thanks for playing!")
            break
        if(you<1 or you>100):
            raise ValueError("The number which you guess it is out of range or invalid guess")
        guess+=1
        if(n==you):
            print(f"You win brother! Your number of guesses is {guess}")
            break
        elif(n<you):
            print("Please enter a lower number!")
        else:
            print("Please enter a higher number")
    except ValueError as e:
        print(e)
    except Exception:
        print("There is some problem!")
