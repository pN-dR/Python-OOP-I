class Team:
    

    def __init__(self, name):
        self.name = name
        self.players = []
        
    def add_player(self, player):
        self.players.append(player)


t1 = Team("Red")
t2 = Team("Blue")

t1.add_player("Alice")
t2.add_player("Bob")

print(t1.players)
print(t2.players)
