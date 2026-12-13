# the encapsulation for the banking system
class Bank:
    def __init__(self,bal,acc):
        self.balance=bal
        self.acc_no=acc
    def debit(self,amount):
        if(amount>self.balance):
            print("Amount is grater than your existing balance")
            print(f"Current balance : {self.balance}")
        else:
            self.balance-=amount
            print(f"Rs. {amount} is debited from your account")
            print(f"Current balance : {self.balance}")
    def credit(self,amount):
        self.balance+=amount
        print(f"Rs. {amount} is credited to your account")
        print(f"Current balance : {self.balance}")
    def getBal(self):
        print(f"Your current balnace is :",self.balance)
acc1=Bank(10000,829292762)
acc1.debit(30000)
acc1.debit(2000)
acc1.credit(5000)
acc1.getBal()
