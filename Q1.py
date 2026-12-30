class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def introduce(self):
        return "Hello, my name is " + self.name + " and I am " + str(self.age) + " years old" 

p = Person("Alice", 20)
print(p.introduce())
