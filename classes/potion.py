class Potion:
    def __init__(self, name, weight, effect):
        self.name = name
        self.weight = weight
        self.effect = effect

    def use(self, player):
        if self.effect == None:
            return False
        if self.effect == "ATK":
            player.power += 10
        if self.effect == "DEF":
            player.defense += 10
        if self.effect == "DEX":
            pass


    def __str__(self):
        return f"{self.name} potion. {self.weight}kg."

    def __repr__(self):
        return f"{self.name} potion. {self.weight}kg."
