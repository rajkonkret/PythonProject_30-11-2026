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

