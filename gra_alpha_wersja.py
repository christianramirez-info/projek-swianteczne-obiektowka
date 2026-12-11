import time
from plecak import Plecak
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
def introduction():
    print("Jesteś jednym z elfów Świętego Mikołaja.")
    time.sleep(1.5)
    print("Był dziś zwykły styczeń 25 taki sam jak i był rok temu.")
    time.sleep(2.5)
    print("Jednak w ten dzień wszystko się zmieni...")
    time.sleep(2.5)
    print("W fabrykę świętego mikołaja włamały się Orkowie nienawidzące świąt i porwali Mikołaja na czarnym helikopterze!")
    time.sleep(5)
    print("Reagowałeś szybko wskoczyłeś w sanie z reniferami i poleciałeś po nich.")
    time.sleep(4.5)
    print("Po kilku godzinach widzisz w oddalu kolosalanych rozmiarów rezydencję na gorze której jest ten sam czarny helikopter.")
    time.sleep(5)
    print("Zostawiasz sanie i wchodzisz w rezydencję aby uratować święta.")
    time.sleep(2.5)
#potem dodam walkę.
def zadaj_cios():
    pass
def zaczencie():
    print("Podchodzisz do wejścia i widzisz dwóch orków ochroniarzy")
    print("Pierwszy Ork:Wstęp zabroniony!")
    print("Drugi Ork:Nie masz tu co robić. Więc lepiej będzie gdy pójdziesz gdzieś indziej!")
    print("Co robisz?")
    print("1.Walka z Orkami")
    print("2.Pojść gdzieś indziej")
    x = input("Wprowadz numer:")
    #Potem dodam że jeżeli klikasz 1 to przerzuca ciebie na nowy plik
    if x == "1":
        zadaj_cios()
    else:
        print("Postonawiasz że nie warte jest to tego i uchodzisz. I jako wynik po tym nowym roku już nikt nigdy nie świętuje nowego roku...")
        print("Zły ending")
print("--------------------")
print("RATOWANIE MIKOLAJA")
print("--------------------")
print("1.zacząć grę")
print("2.wyjść")
print("--------------------")
r = input(":")
if r == "1":
    introduction()
    zaczencie()
else:
    pass
