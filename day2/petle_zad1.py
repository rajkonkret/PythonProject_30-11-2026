# pętla - możliwość wykonania kodu wielokrotnie
# for - pętla iteracyjna

for i in range(5):  # od 0 do 4
    print(i)

for i in range(20):
    pass  # nic nie rób

print(i)  # 19

for i in range(5, 9):  # od 5 do 8
    print(i)

for _ in range(10):  # niema zmienna
    print("Test podłoga")
    print(_)  # 9

for i in range(5):
    print(i * 2)
    print(i + 2)

print("wyjscie z pętli")  # wyjscie z pętli

for i in range(10):
    if i % 2 == 0:
        print(i, "parzysta")
# 0 parzysta
# 2 parzysta
# 4 parzysta
# 6 parzysta
# 8 parzysta

# parzyste do listy
lista3 = []
for i in range(10):
    if i % 2 == 0:
        lista3.append(i)

print(lista3)  # [0, 2, 4, 6, 8]

# list comprehensions
lista3 = [j for j in range(20) if j % 2 == 0]
print(lista3)
# [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# przerobic lotto na pętle
# wylosowane do nowej listy
import random

lista_kul = list(range(1, 50))  # od 1 do 49
lista_wyl = []

for _ in range(6):
    kula = random.choice(lista_kul)
    lista_kul.remove(kula)
    print(kula)  # 11
    lista_wyl.append(kula)

print(lista_wyl)  # [36, 24, 45, 39, 29, 1]

# wypisac elementy z listy lista_wyl
for i in range(len(lista_wyl)):  # i jest indeksem
    print(lista_wyl[i])

for i in lista_wyl:  # pod i podstawi kolejne elementy
    print(i)

print(50 * "-")

lista_nazwy = ["Ala", "Tomek", "Zenek", 'Basia']

for p in lista_nazwy:
    print(p)
# --------------------------------------------------
# Ala
# Tomek
# Zenek
# Basia

# 0 Ala
for p in lista_nazwy:
    print(f"{lista_nazwy.index(p)}, {p}")
# 0, Ala
# 1, Tomek
# 2, Zenek
# 3, Basia

for i in range(len(lista_nazwy)):
    print(f"{i}, {lista_nazwy[i]}")
# 0, Ala
# 1, Tomek
# 2, Zenek
# 3, Basia

# enumerate() - numeruje elementy i zwraca numer i element kolekcji
for i in enumerate(lista_nazwy):
    print(i)
# (0, 'Ala')
# (1, 'Tomek')
# (2, 'Zenek')
# (3, 'Basia') -> 3, Basia

for i, o in enumerate(lista_nazwy):
    print(i, o, sep=", ")
# 0, Ala
# 1, Tomek
# 2, Zenek
# 3, Basia

for i, o in enumerate(lista_nazwy, start=1):
    print(i, o, sep=", ")
# 1, Ala
# 2, Tomek
# 3, Zenek
# 4, Basia

for i in range(-10, 0):
    print(i)

for i in range(-10, 0, 2):  # (start, stop, krok)
    print(i)

for i in range(10, 0, -1):
    print(i)

lista_nazwy = ["Ala", "Tomek", "Zenek", 'Basia']
# lista_nazwy = ["Ala", "Tomek", "Zenek", 'Basia', "Marta"]
wiek = [24, 18, 34, 20]

# Ala 24
for i in range(len(lista_nazwy)):
    print(f"{lista_nazwy[i]}, {wiek[i]}")
    # dla różnych długości IndexError: list index out of range

lista_nazwy = ["Ala", "Tomek", "Zenek", 'Basia', "Marta"]
wiek = [24, 18, 34, 20]
# zip() - łączy kolekcje
for i in zip(lista_nazwy, wiek):
    print(i)
# ('Ala', 24)
# ('Tomek', 18)
# ('Zenek', 34)
# ('Basia', 20)

for o, w in zip(lista_nazwy, wiek):
    # for o, w in zip(lista_nazwy, wiek, strict=True): # ValueError: zip() argument 2 is shorter than argument 1
    print(o, w)
# Ala 24
# Tomek 18
# Zenek 34
# Basia 20

# zip_longest()

# 0 Ala 24
for i in enumerate(zip(lista_nazwy, wiek)):
    print(i)
# (0, ('Ala', 24))
# (1, ('Tomek', 18))
# (2, ('Zenek', 34))
# (3, ('Basia', 20)) -> a, b
a, b = (3, ('Basia', 20))
print(a, b)
c, d = ('Basia', 20)
print(c, d)
a, (c, d) = (3, ('Basia', 20))

for i, (w, o) in enumerate(zip(lista_nazwy, wiek)):
    print(i, w, o)
    # 0 Ala 24
    # 1 Tomek 18
    # 2 Zenek 34
    # 3 Basia 20
