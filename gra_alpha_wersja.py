#Potem trzeba zmienić str w potion na repr, i dodać do self do items w plecak
import time
import random
from postac import Postac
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
def zaczencie():
    print("Podchodzisz do wejścia i widzisz orka ochroniacza")
    time.sleep(2.5)
    print("Stary Ork :Wstęp zabroniony!")
    time.sleep(1.5)
    print("Stary Ork:Nie masz tu co robić. Więc lepiej by było gdy pójdziesz gdzieś indziej!")
    time.sleep(4.5)
    print("Co robisz?")
    time.sleep(1.5)
    print("1.Walka z Orkiem")
    print("2.Pojść gdzieś indziej")
    x = input("Wprowadz numer:")
    if x == "1":
        print(imie,":Ja nigdzie nie idę")
        time.sleep(1.5)
        print("Stary Ork:Kim ty myślisz jesteś chłopie? Będziesz zaraz błagał o przeprosiny!")
        time.sleep(2.5)
        bitwa(gracz,Ork_Ochroniarz)
        if gracz.hp==0:
            pass
        else:
            print("Pokonujesz Starego Orka ochroniarza i wchodzisz...")
            time.sleep(2.5)
            print("Przed tobą jest duża hala. Na drugim piętrze są czerwone drzwi a na dole zielone")
            time.sleep(3)
            print("W które ty wchodzisz?")
            print("Czerwone:1")
            print("Zielone:2")
            y=input(":")
            if y == "1":
                print("Wchodzisz do czerwonych drzwi i znajdujesz miksturę siły!")
                plecak.append("Mikstura Sily")
                time.sleep(1.5)
                print("Kontynuujesz dalej...")
                time.sleep(1.5)
                losowa_bitwa()
                if gracz.hp==0:
                    pass
                zakonczenie()
            elif y == "2":
                print("Wchodzisz do zielonych drzwi i znajdujesz miksturę zdrowia!")
                plecak.append("Mikstura Zdrowia")
                time.sleep(1.5)
                print("Kontynuujesz dalej...")
                time.sleep(1.5)
                losowa_bitwa()
                if gracz.hp==0:
                    pass
                zakonczenie()
    else:
        print("Postonawiasz że nie warte jest to tego i uchodzisz. I jako wynik po tym nowym roku już nikt nigdy nie świętuje świąt...")
        print("Zły ending")
def bitwa(gracz,atakujacy):
        print("Bitwa między",gracz,"i",atakujacy,"Się zaczyna!")
        while True:
            print("Co robisz?")
            print("1.Zajrzeć w plecak")
            print("2.Atakować")
            print("3.Sprawdzić swój stan")
            i = input(":")
            if i == "1":
                print("Przedmioty w plecaku",plecak)
                print("Co wybierasz?")
                g=input(":")
                for i in plecak:
                    if i == g:
                        if g == "Bandaż":
                            leczyc_sie(gracz)
                            plecak.remove("Bandaż")
                        elif g == "Mikstura Sily":
                            gracz.power += 10
                            plecak.remove("Mikstura Sily")
                        elif g == "Mikstura Zdrowia":
                            gracz.hp_max+=10
                            gracz.hp=gracz.hp_max
                            plecak.remove("Mikstura Zdrowia")
            elif i == "2":
                if gracz.hp>gracz.hp_max:
                    gracz.hp=gracz.hp_max
                kostka = random.randint(1, 20)
                if kostka > 10:
                    print("Atakujesz",atakujacy.name,"!")
                    gracz.attack(atakujacy)
                    if atakujacy.hp < 0:
                        atakujacy.hp = 0
                    print(atakujacy)
                else:
                    print("Nie trafiłeś!")
                kostka = random.randint(1, 20)
                if atakujacy.hp <= 0:
                    print(atakujacy.name,"Jest pobity!")
                    gracz.power+=2
                    gracz.defense+=1
                    if gracz.hp>gracz.hp_max:
                        gracz.hp=gracz.hp_max
                    elif gracz.hp<gracz.hp_max:
                        gracz.hp=gracz.hp_max
                    print(gracz)
                    break
                if kostka > 10:
                    print(atakujacy.name,"Ciebie atakuje!")
                    atakujacy.attack(gracz)
                    if gracz.hp < 0:
                        gracz.hp = 0
                    print(gracz)
                    if gracz.hp <= 0:
                        gracz.hp = 0
                        print("Przegrywasz!")
                        break
                else:
                    print(atakujacy,"Nie trafia!")
            elif i == "3":
                print(gracz)
def losowa_bitwa():
    c= random.choice(Orkowie)
    print("Otwierasz kolejne drzwi za którymi stoi",c.name)
    bitwa(gracz,c)
    Orkowie.remove(c)
def zakonczenie():
    print("Wkońcu docierasz do końca")
    time.sleep(2)
    print("Widzisz  związanego mikołaja na krześle obok którego stoi grinch.")
    bitwa(gracz,Grinch)
    if gracz.hp == 0:
        pass
    print("Gratulacje! Udało ci się uratować święta! I do tego zostałeś bohaterem biegunu północnego!")

def leczyc_sie(gracz):
    gracz.hp+=8
Ork = Postac("Ork",20,30,8,2)
Mocny_Ork = Postac("Mocny Ork",30,45,10,4)
Slaby_Ork = Postac("Slaby Ork",14,14,4,1)
Grinch = Postac("Grinch",5,5,10,6)
mikstura_sily= "Mikstura Sily"
mikstura_zdrowia= "Mikstura Zdrowia"
print("--------------------")
print("RATOWANIE MIKOŁAJA")
print("--------------------")
print("1.zacząć grę")
print("2.wyjść")
print("--------------------")
r = input(":")
if r == "1":
    plecak = ["Bandaż"]
    imie=input("Jak masz na imie?:")
    gracz = Postac(imie,20,20,7,1)
    Ork_Ochroniarz= Postac("Stary Ork",14,14,4,1)
    Orkowie=[Ork,Mocny_Ork,Slaby_Ork]
    introduction()
    zaczencie()
else:
    pass
