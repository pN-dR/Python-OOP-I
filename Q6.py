class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        self.__balance += self.amount



account = BankAccount(100)

account.deposit(50)

print(account.get_balance())
