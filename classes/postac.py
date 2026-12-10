from classes.plecak import Plecak

class Postac:
    def __init__(self, name, hp, hp_max, power, defense, space=20):
        self.name = name
        self.hp = hp
        self.hp_max = hp_max
        self.power = power
        self.defense = defense
        self.space = Plecak(space)

    def vital_check(self):
        return self.hp > 0

    def damage(self, ammount):
        if self.defense < 0:
            self.hp -= ammount
        else:
            self.hp -= (ammount/self.defense)

    def attack(self, target):
        target.damage(self.power)

    def heal(self, ammount):
        self.hp += ammount
        if self.hp > self.hp_max:
            self.hp = self.hp_max

    def __str__(self):
        return f"{self.name}, {self.hp}/{self.hp_max}HP. {self.power}ATK {self.defense}DEF"