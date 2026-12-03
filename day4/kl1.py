# klasa - przepis, szablon
# cechy (zmienne)
# metody (funkcje)
# obiekt - instancja klasy
#  klasa musi byc najpierw zadeklarowana
# torzenie obiektu klasy uruchamia metodę inicjalizującą (konstruktor) __init__
# __del__ - destruktor
# paradygmaty -> hermetyzacja, dziedziczenie, polimorfizm, abstrakcja

# PascalCase, UpperCamelCase
class Human:
    # pass
    """Klasa Human opisująca człowieka w pythonie"""

    imie = ""
    wiek = None
    plec = "k"

    def powitanie(self):
        print(f"Nazywam się: {self.imie}")  # cz1.imie

    # napisac metode ruszaj()
    # w zależności od płci
    # Ruszyłem w drogę
    # Ruszyłam w drogę

    def ruszaj(self):

        if self.plec == "m":
            print("Ruszyłem w drogę")
        else:
            print("Ruzyłam w drogę")

    def __str__(self):
        return f"{self.imie=} {self.wiek=} {self.plec=}"


# print(Human.__doc__)
# Klasa Human opisująca człowieka w pythonie
# cd day4 - wejscie do katalogu
# cd .. - wyjscie w góre
# pydoc -b - serwer dokumentacji
# pydoc -w kl1

cz1 = Human()
print(cz1)
# <__main__.Human object at 0x000001E8ACA87380>
# po dopisaniu __str__
# self.imie='' self.wiek=None self.plec='k'

print(cz1.imie)
print(cz1.wiek)
print(cz1.plec)

cz1.imie = "radek"
cz1.wiek = 38
cz1.plec = "m"

print(cz1.imie)
print(cz1.wiek)
print(cz1.plec)

# obiekt odmiennej płci
cz2 = Human()
cz2.imie = "Anna"
cz2.wiek = "34"

print(cz2.imie)
print(cz2.wiek)
print(cz2.plec)
# Anna
# 34
# k

cz1.powitanie()
cz2.powitanie()
# Nazywam się: radek
# Nazywam się: Anna

cz1.ruszaj()
cz2.ruszaj()
# Ruszyłem w drogę
# Ruzyłam w drogę

lista = [cz1, cz2]
for i in lista:
    i.ruszaj()
# Ruszyłem w drogę
# Ruzyłam w drogę
