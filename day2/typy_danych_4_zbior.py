# zbiór (set)  - przechowuje unikalne wartości
# nie zachowuje kolejności
# nie mają indeksu
# hashowane

lista = [44, 55, 66, 777, 33, 22, 11, 33, 11, 777]
zbior = set(lista)  # rzutowanie na zbiór
print(type(zbior))  # <class 'set'>
print(zbior)  # {33, 66, 777, 11, 44, 22, 55}

sortowanie = sorted(zbior)
print(sortowanie)  # [11, 22, 33, 44, 55, 66, 777]

# pusty zbiór
zb2 = set()  # tylko i wyłacznie z apomocą słowka set()
print(zb2)  # set()
print(type(zb2))  # <class 'set'>

# dodawanie do zbioru
zbior.add(33)
zbior.add(33)
zbior.add(33)
zbior.add(24)
zbior.add(33)
zbior.add(18)
zbior.add(33)
zbior.add(33)
zbior.add(12)
zbior.add(25)
zbior.add(25)
zbior.add(33)
print(zbior)
# {33, 66, 777, 11, 44, 12, 18, 22, 55, 24, 25}

# usunięcie ze zbioru
zbior.remove(55)
print(zbior)  # {33, 66, 777, 11, 44, 12, 18, 22, 24, 25}

# pop()
print(zbior.pop())  # 33, usunie pierwszy element

zmienna = zbior.pop()
print(f"Zmienna: {zmienna}")
print("Zmienna:", zmienna)
# Zmienna: 66
# Zmienna: 66

zbior_2 = {667, 11, 44, 12.34, 18, 52, 667, 62}
print(zbior_2)  # {18, 667, 52, 11, 44, 12.34, 62}

# operacje na zbiorach

# suma zbiorów, zwraca nowy zbiór
print(zbior | zbior_2)  # {777, 11, 44, 12, 12.34, 18, 52, 22, 24, 25, 667, 62}
print(zbior.union(zbior_2))  # {777, 11, 44, 12, 12.34, 18, 52, 22, 24, 25, 667, 62}

# częśc wspólna zbiorów
print(zbior & zbior_2)  # {18, 11, 44}
print(zbior.intersection(zbior_2))  # {18, 11, 44}

# różnica zbiorów
print(zbior - zbior_2)  # {777, 12, 22, 24, 25}
print(zbior.difference(zbior_2))  # {777, 12, 22, 24, 25}
print(zbior_2.difference(zbior))  # {667, 52, 12.34, 62}

# zmiana bazowego zbioru
print(zbior.update(zbior_2))  # None - nie tworzy nowego zbioru
print(zbior)  # {777, 11, 44, 12, 12.34, 18, 52, 22, 24, 25, 667, 62} zmiana oryginału

# zamiana zbioru na krokte i liste
krotka = tuple(zbior)
lista = list(zbior)

print(krotka)  # (777, 11, 44, 12, 12.34, 18, 52, 22, 24, 25, 667, 62)
print(lista)  # [777, 11, 44, 12, 12.34, 18, 52, 22, 24, 25, 667, 62]

# in - sprawdzenie czy dany element istnieje w kolekcji

print(667 in lista)  # True
print(667 in zbior)  # True
print(667 in krotka)  # True
print(567 in lista)  # False
