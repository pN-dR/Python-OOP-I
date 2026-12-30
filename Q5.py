class ShoppingCart:
    

    def __init__(self, owner):
        self.owner = owner
        self.items = []

    def add_item(self, item):
        self.items.append(item)


alice = ShoppingCart("Alice")
bob = ShoppingCart("Bob")

alice.add_item("Laptop")

print(alice.items)
print(bob.items)
