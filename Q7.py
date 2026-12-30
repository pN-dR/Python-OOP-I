class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount

    def transfer(self, other, amount):
        if amount <= self.balance:
            self.balance -= amount
            other.balance += amount
        else:
            print("Not enough funds")


alice = BankAccount("Alice", 100)
bob = BankAccount("Bob", 50)

alice.transfer(bob, 30)

print(alice.balance)
print(bob.balance)
