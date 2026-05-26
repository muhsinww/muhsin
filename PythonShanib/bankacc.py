class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner=owner
        self.balance=balance

    def deposit(self,amount):
        self.balance+=amount
        print("Balance:",self.balance)

    def withdraw(self,amount):
        if amount>self.balance:
            print("Insufficient balance")
        else:
            self.balance-=amount
            print("Balance:",self.balance)

obj=BankAccount("Adolf H.",1000)

obj.deposit(500)
obj.withdraw(2500)