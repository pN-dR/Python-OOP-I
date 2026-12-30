class Product:
    def __init__(self,product, price):
        self.product = product
        self.price = price

class ShoppingCart:

    def __init__(self):
        self.products = []


    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, product):
        if product in self.products:
            self.products.remove(product)

    def total(self):
        total = 0
        for product in self.products:
            total += product.price
        return total



laptop = Product("Laptop", 1000)
mouse = Product("Mouse", 50)
keyboard = Product("Keyboard", 100)

cart = ShoppingCart()

cart.add_product(laptop)
cart.add_product(mouse)
cart.add_product(keyboard)

print(cart.total())

cart.remove_product(mouse)

print(cart.total())
