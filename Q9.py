class A:
    x = 999

    def __init__(self):
        self.x = 20


a = A()

print(a.x)

del a.x

print(a.x)
