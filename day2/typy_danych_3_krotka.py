# krotka (tuple) - kolekcja niemutowalna, tylko do odczytu
# pozwala efektywniej zarządzać pamięcią
# krotka jako stała - szczególny przypadek zmiennej

tupla_imiona = "Zenek", "Tomek", "Marek", "Ania"
print(type(tupla_imiona))  # <class 'tuple'>
print(tupla_imiona)  # ('Zenek', 'Tomek', 'Marek', 'Ania')

# tupla_liczby = 43, 55, 22.34, 11, 200
tupla_liczby = (43, 55, 22.34, 11, 200)
print(type(tupla_liczby))  # <class 'tuple'>
print(tupla_liczby)  # (43, 55, 22.34, 11, 200)

tupla_jeden = (45,)  # PEP8 zaleca nawias dla krotki jednoelementowej
# tupla_jeden = 45,
print(type(tupla_jeden))  # <class 'tuple'>
print(tupla_jeden)  # (45,)

del tupla_jeden
# print(tupla_jeden)  # NameError: name 'tupla_jeden' is not defined

# tupla_liczby[0] = 123 # TypeError: 'tuple' object does not support item assignment

print(tupla_imiona)
# ('Zenek', 'Tomek', 'Marek', 'Ania')

print(tupla_imiona.index("Tomek"))  # index 1
print(tupla_imiona.count("Tomek"))  # występuje 1 raz

print(len(tupla_imiona))  # 4 elementy
