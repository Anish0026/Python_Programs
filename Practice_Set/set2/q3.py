initial_amount=50000
with_amount=int(input("Enter withdrawal amount: "))
if(with_amount>25000 or with_amount<100 or with_amount%100!=0):
    print("Invalid withdrawal amount. Please enter an amount between 100 and 25000, in multiples of 100.")
else:
    if(with_amount>initial_amount):
        print("Insufficient balance. Your current balance is:", initial_amount)
    else:
        initial_amount-=with_amount
        print("Withdrawal successful!\nWithdrawn amount is:", with_amount, "\nRemaining balance is:", initial_amount)
