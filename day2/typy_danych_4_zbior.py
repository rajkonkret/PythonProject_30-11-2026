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
