class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __eq__(self,a2):
            return (self.name == a2.name) and (self.age == a2.age)


p1 = Person("Alice", 20)
p2 = Person("Alice", 20)
p3 = Person("Bob", 20)

print(p1 == p2)
print(p1 == p3)
