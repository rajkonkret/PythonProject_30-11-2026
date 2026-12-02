# funkcje zwracające wynik
# kończy się słowkiem return

a = 9
b = 98


def dodaj():
    return a + b  # zwraca wynik


print(dodaj())  # 107


# funkcje odejmij z trzema arg domysl
def odejmij(a=0, b=0, c=0):
    return a - b - c


print(odejmij())
print(odejmij(1))
print(odejmij(1, 2))
print(odejmij(c=9, a=1, b=2))
print(odejmij(1, b=8))  # -7

wynik = odejmij(8, 9)
print("Wynik:", wynik)  # Wynik: -1


def oblicz_vat(kwota, vat=23):
    return kwota * (100 + vat) / 100


print(oblicz_vat(1000))  # 1230.0

zm = oblicz_vat(1000)
if zm == 1230:
    print("Ok")  # Ok

print(dodaj() + odejmij(4, 8))  # 103
