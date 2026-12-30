class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
    def withdraw(self, amount):
        if self.balance - amount >= 0:
            self.balance -= amount 
        else:
            print("Not enough funds")

account = BankAccount(100)

account.deposit(50)
account.withdraw(30)

print(account.balance)
