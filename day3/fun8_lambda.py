# funkcje lambda
# skrócony zapis funkcji
# lambda zawsze zwraca wynik - return
# funkcja anonimowa
from functools import reduce


def odejmij(a, b):
    return a - b


print(odejmij(6, 90))  # -84

odejmij2 = lambda a, b: a - b  # return
print(odejmij2(6, 90))  # -84

# przerobi na lambdę
# def oblicz_vat(kwota, vat=23):
#     return kwota * (100 + vat) / 100

oblicz_vat = lambda kwota, vat=23: kwota * (100 + vat) / 100
print(oblicz_vat(10000))  # 12300.0

wiek = lambda x: "dziecko" if x < 10 else ("nastolatek" if x < 18 else "dorosły")
print(wiek(10))  # nastolatek
print(wiek(18))  # dorosły

lista = [1, 2, 14, 24, 50, 67, 80, 100, 200, 500]

# stworzyc listę z elementów tej listy pomnożonych przez 2

# mapowanie danych
l1 = []
for i in lista:
    l1.append(i * 2)
print(l1)  # [2, 4, 28, 48, 100, 134, 160, 200, 400, 1000]

l2 = [i * 2 for i in lista]
print(l2)  # [2, 4, 28, 48, 100, 134, 160, 200, 400, 1000]


def zmien(x):
    return x * 2


l3 = []
for i in lista:
    l3.append(zmien(i))
print(l3)  # [2, 4, 28, 48, 100, 134, 160, 200, 400, 1000]
# map() - wykonuje funkcję na kolejnych argumentach kolekcji
# funkcje wyższego rzędu - jako argument przyjmuje inną funkcję

print(f"Zastosowanie map(): {list(map(zmien, lista))}")
# Zastosowanie map(): [2, 4, 28, 48, 100, 134, 160, 200, 400, 1000]

# lambda jako funkcja anonimowa
print(f"Zastosowanie map(): {list(map(lambda x: x * 2, lista))}")
# Zastosowanie map(): [2, 4, 28, 48, 100, 134, 160, 200, 400, 1000]
print(f"Zastosowanie map(): {list(map(lambda x: x * 4, lista))}")
print(f"Zastosowanie map(): {list(map(lambda x: x * 5, lista))}")
# Zastosowanie map(): [5, 10, 70, 120, 250, 335, 400, 500, 1000, 2500]


# filtrowanie danych
# filter()
print(f"Zastosowanie filter(): {list(filter(lambda x: x < 5, lista))}")
print(f"Zastosowanie filter(): {list(filter(lambda x: x < 100, lista))}")
print(f"Zastosowanie filter(): {list(filter(lambda x: x > 50, lista))}")
# Zastosowanie filter(): [1, 2]
# Zastosowanie filter(): [1, 2, 14, 24, 50, 67, 80]
# Zastosowanie filter(): [67, 80, 100, 200, 500]
print(f"Zastosowanie filter(): {list(filter(lambda x: x > 50 and x < 200, lista))}")
print(f"Zastosowanie filter(): {list(filter(lambda x: 50 < x < 200, lista))}")

# Zastosowanie filter(): [67, 80, 100]
# Zastosowanie filter(): [67, 80, 100]

# reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates ((((1+2)+3)+4)+5)
print(reduce(lambda x, y: x + y, [1, 2, 3, 4, 5]))  # 15
print(reduce(lambda x, y: x * y, [1, 2, 3, 4, 5]))  # 120

slowa = ["kot", "samochod", "pies", "dom"]
# wynik = sorted(slowa)  # sortowanie wg alfabetu
wynik = sorted(slowa, key=lambda x: len(x))  # sortowanie wg długosci słowa
print(wynik)  # ['dom', 'kot', 'pies', 'samochod'] po alfabecie
# ['kot', 'dom', 'pies', 'samochod'] po długosci
