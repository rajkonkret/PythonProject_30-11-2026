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
