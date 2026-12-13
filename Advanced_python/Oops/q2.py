class account:
    def __init__(self,balance,account_no):
        self.balance=balance
        self.account_no=account_no

    def debit(self,debited_value):
        self.balance-=debited_value
        print("rs",debited_value,"was debited")
        print("total balance is :- ",self.print())
    def credit(self,credit_value):
        self.balance+=credit_value
        print("rs",credit_value,"was credited")
        print("total balance is :- ",self.print())
    def print(self):
        return self.balance

acc1=account(10000,37463946)
print("The balnace is :- ",acc1.balance)

print("The account number is :- ",acc1.account_no)
acc1.debit(2000)
acc1.credit(2000)
