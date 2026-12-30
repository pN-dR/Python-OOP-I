class Counter:
    count = 100

    def __init__(self):

        self.number = Counter.count
        Counter.count += 1


a = Counter()
b = Counter()
c = Counter()

print(a.number)
print(b.number)
print(c.number)
print(Counter.count)
