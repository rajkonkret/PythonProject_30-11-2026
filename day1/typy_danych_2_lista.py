# kolekcje

# lista - pozwala przechowac dowolna ilosć elementów, róznego typu na raz, zachowuje kolejność

# pusta lista
lista = []
print(lista)  # []
print(type(lista))  # <class 'list'>

pusta_lista = list()
print(pusta_lista)
print(type(pusta_lista))
# []
# <class 'list'>

# dodawanie elementów do listy
lista.append("Piotr")
lista.append("Tomek")
lista.append("Radek")
lista.append("Zenek")
lista.append("Dawid")
lista.append("Rafał")
lista.append("Aneta")
lista.append("Gosia")
print(lista)
# ['Piotr', 'Tomek', 'Radek', 'Zenek', 'Dawid', 'Rafał', 'Aneta', 'Gosia']

print(len(lista))  # 8
# ['Piotr', 'Tomek', 'Radek', 'Zenek', 'Dawid', 'Rafał', 'Aneta', 'Gosia']
#     0         1       2         3       4        5        6        7

# wyświetlić po indeksie

print(lista[1])  # Tomek
print(lista[6])  # Aneta

# print(lista[10])  # IndexError: list index out of range

print(lista[len(lista) - 1])  # Gosia
print(lista[-1])  # Gosia
print(lista[-2])  # Aneta
# ['Piotr', 'Tomek', 'Radek', 'Zenek', 'Dawid', 'Rafał', 'Aneta', 'Gosia']
#     0         1       2         3       4        5        6        7
#     -8        -7      -6        -5      -4       -3       -2       -1

# slicowanie - fragment
print(lista[0:3])  # [start:stop], ['Piotr', 'Tomek', 'Radek'] -> 012
print(lista[:3])  # ['Piotr', 'Tomek', 'Radek']

print(lista[2:])  # ['Radek', 'Zenek', 'Dawid', 'Rafał', 'Aneta', 'Gosia'], z ostatnim włącznie
print(lista[2:7])  # ['Radek', 'Zenek', 'Dawid', 'Rafał', 'Aneta'] bez ostatniego

print(lista[2:10])  # ['Radek', 'Zenek', 'Dawid', 'Rafał', 'Aneta', 'Gosia']
print(lista[15:20])  # []

print(lista[:])
# ['Piotr', 'Tomek', 'Radek', 'Zenek', 'Dawid', 'Rafał', 'Aneta', 'Gosia']

# ['Piotr', 'Tomek', 'Radek', 'Zenek', 'Dawid', 'Rafał', 'Aneta', 'Gosia']
#     0         1       2         3       4        5        6        7
#     -8        -7      -6        -5      -4       -3       -2       -1

print(lista[2:0])  # []
print(lista[-2:0])  # [] -> [6:0]
print(lista[0:-2])  # ['Piotr', 'Tomek', 'Radek', 'Zenek', 'Dawid', 'Rafał']
print(lista[-5:-2])  # ['Zenek', 'Dawid', 'Rafał']

a = None
b = None
print(lista[a:b])  # [:]
# ['Piotr', 'Tomek', 'Radek', 'Zenek', 'Dawid', 'Rafał', 'Aneta', 'Gosia']

# wygenerowac listę z zakresu 0 do 14
# lista_15 = [0, 1, 2, 3, 4...]

# range()
lista_15 = list(range(15))  # od 0 do 14
print(lista_15)
# [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]

print(lista_15[::2])  # [start:stop:krok], [0, 2, 4, 6, 8, 10, 12, 14]
print(lista_15[::3])  # [start:stop:krok], [0, 3, 6, 9, 12]

print(lista_15[::-1])  # odwrotna kolejność
# [14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]

print(list(range(5, 15, 2)))  # [5, 7, 9, 11, 13] (start, stop, krok)

lista1 = [1, 2, 3]
lista2 = [4, 5, 6]
print(lista1 + lista2)  # [1, 2, 3, 4, 5, 6]

lista1.append(list(range(5, 9)))  # jako lista w liście
print(lista1)  # [1, 2, 3, [5, 6, 7, 8]]

lista2.extend(list(range(6, 10)))  # jako kolejny eleemnt listy
print(lista2)  # [4, 5, 6, 6, 7, 8, 9]

# python nie ma tablic

tablice = [[1, 2], [3, 4]]
print(tablice)  # [[1, 2], [3, 4]]
# numpy - biblioteka do pracy z tablicami/macierzami

print(lista)
# ['Piotr', 'Tomek', 'Radek', 'Zenek', 'Dawid', 'Rafał', 'Aneta', 'Gosia']

# nadpisanie na wskazanym indeksie
lista[6] = "Mirek"
print(lista)
# ['Piotr', 'Tomek', 'Radek', 'Zenek', 'Dawid', 'Rafał', 'Mirek', 'Gosia']

# lista[:-2] = "Mirek"
# print(lista) # ['M', 'i', 'r', 'e', 'k', 'Mirek', 'Gosia']

# dopisanie elementu na wskazanym miejscu (indeksie)
lista.insert(1, "Ola")
print(lista)
# ['Piotr', 'Ola', 'Tomek', 'Radek', 'Zenek', 'Dawid', 'Rafał', 'Mirek', 'Gosia']

# sprawdzanie indeksu
print(lista.index("Radek"))  # index 3

# dopiasc element taki sam jak jest juz w liscie
# sprawdzic numer indeksu
lista.append("Radek")
print(lista)
# ['Piotr', 'Ola', 'Tomek', 'Radek', 'Zenek', 'Dawid', 'Rafał', 'Mirek', 'Gosia', 'Radek']
print(lista.index("Radek"))  # 3, pierwszy z lewej

# usunięcie elemntu z listy (pierwszy z lewej)
lista.remove("Radek")
print(lista)
# ['Piotr', 'Ola', 'Tomek', 'Zenek', 'Dawid', 'Rafał', 'Mirek', 'Gosia', 'Radek']

# usunięcie po indeksie, zwraca co usunęło
# pop()
print(lista.pop(2))  # Tomek
print(lista)
# ['Piotr', 'Ola', 'Zenek', 'Dawid', 'Rafał', 'Mirek', 'Gosia', 'Radek']

zmienna = lista.pop()  # usunie ostatni
print(zmienna)  # Radek

# typy prosty
a = 1
b = 3
a = b
print(f"{a=}, {b=}")  # a=3, b=3

b = 9
print(f"{a=}, {b=}")  # a=3, b=9

# kolekcje

lista2 = lista  # kopia adresu, referencja
lista_copy = lista.copy()  # kopia elementów listy pod nowym adresem
print(lista)
print(lista2)
print(lista_copy)
# ['Piotr', 'Ola', 'Zenek', 'Dawid', 'Rafał', 'Mirek', 'Gosia']
# ['Piotr', 'Ola', 'Zenek', 'Dawid', 'Rafał', 'Mirek', 'Gosia']
# ['Piotr', 'Ola', 'Zenek', 'Dawid', 'Rafał', 'Mirek', 'Gosia']

lista.clear()  # usunie wszystkie elemnty z listy
print(lista)  # []
print(lista2)  # []
print(lista_copy)
# ['Piotr', 'Ola', 'Zenek', 'Dawid', 'Rafał', 'Mirek', 'Gosia']

# id()
print(id(lista))  # 1878109641344
print(id(lista2))  # 1878109641344
print(id(lista_copy))  # 1878111561152

liczby = [54, 999, 12.34, 34, 567, 999]
print(type(liczby))  # <class 'list'>

# wypisac liste
# nadpisac 4 element
# wyciagnac elementy od 1 do 3 włącznie
# wypisac po indeksie dodatnim i ujemnym
print(liczby)
liczby[3] = 666
print(liczby[0:3])  # [54, 999, 12.34]
print(liczby[4])  # 567
print(liczby[-4])  # 12.34
print(liczby)  # [54, 999, 12.34, 666, 567, 999]

liczby.sort()
print(liczby)
# [12.34, 54, 567, 666, 999, 999]

# dodac do listy str i posortowac
liczby.append("A")
print(liczby)  # [12.34, 54, 567, 666, 999, 999, 'A']

# liczby.sort() # TypeError: '<' not supported between instances of 'str' and 'int'

print(ord("A"))  # kod ascii znaku A -> 65
# print(ord("AB"))  # TypeError: ord() expected a character, but string of length 2 found

print(chr(65))  # A - wypisanie znaku o kodzie ascii

print(lista_copy)
lista_copy.sort()
print(lista_copy)
# ['Dawid', 'Gosia', 'Mirek', 'Ola', 'Piotr', 'Rafał', 'Zenek']

lista_copy.append("Karolina")
print(lista_copy)
# ['Dawid', 'Gosia', 'Mirek', 'Ola', 'Piotr', 'Rafał', 'Zenek', 'Karolina']

lista_copy.sort(reverse=True)
print(lista_copy)
# ['Zenek', 'Rafał', 'Piotr', 'Ola', 'Mirek', 'Karolina', 'Gosia', 'Dawid']

tekst = 'Pyth on .'

# [], list()

lista1 = [tekst]
print(lista1)  # ['Pyth on .']

# rozpakowanie sekwencji
lista2 = list(tekst)
print(lista2)  # ['P', 'y', 't', 'h', ' ', 'o', 'n', ' ', '.']

krotka = tuple(lista_copy)
print(krotka)
# ('Zenek', 'Rafał', 'Piotr', 'Ola', 'Mirek', 'Karolina', 'Gosia', 'Dawid')
