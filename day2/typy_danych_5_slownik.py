# słownik para klucz wartosc
# {'user' : 'Radek'}
# klucze nie mogą sie powtarzać
# odpowiednik jsona

# pusty słownik
dictionary = {}
print(type(dictionary))  # <class 'dict'>
print(dictionary)  # {}

dict_1 = dict()
print(dict_1)  # {}
print(type(dict_1))  # <class 'dict'>

# dodawanie elementu do słownika
dictionary['imie'] = "Radek"
print(dictionary)  # {'imie': 'Radek'}

# klucz wiek
dictionary['wiek'] = 41
print(dictionary)  # {'imie': 'Radek', 'wiek': 41}

print(dictionary.keys())  # dict_keys(['imie', 'wiek'])
print(dictionary.values())  # dict_values(['Radek', 41])
print(dictionary.items())  # dict_items([('imie', 'Radek'), ('wiek', 41)])

# nadpisanie
dictionary['imie'] = "Tomek"
print(dictionary)  # {'imie': 'Tomek', 'wiek': 41}

dictionary['imie'] = ['Radek', "Tomek", "Anna"]
print(dictionary)
# {'imie': ['Radek', 'Tomek', 'Anna'], 'wiek': 41}

# Tomek
print(dictionary['imie'])  # ['Radek', 'Tomek', 'Anna']
print(dictionary['imie'][1])  # Tomek

# print(dictionary['Imie'])  # KeyError: 'Imie'
print(dictionary['Imie'.lower()])  # ['Radek', 'Tomek', 'Anna']

print(dictionary.get("Imie"))  # None
print(dictionary.get("Imie", "default"))  # default

print(chr(223))  # ß
print("\u00DF")  # ß
print("\N{LATIN SMALL LETTER SHARP S}")  # ß

name1 = "GROSS"
name2 = "groß"

print(name1 == name2)  # False
print(name1.lower() == name2.lower())  # False
# Return a version of the string suitable for caseless comparisons.
print(name1.casefold() == name2.casefold())  # True

dictionary.update({'date': '12-12-2045'})
print(dictionary)
# {'imie': ['Radek', 'Tomek', 'Anna'], 'wiek': 41, 'date': '12-12-2045'}

dict_small = {'x': 20}
dict_small.update([('y', 3), ("z", 6)])
print(dict_small)
# {'x': 20, 'y': 3, 'z': 6}

# input() - wprowadzanie danych, zwraca str
# tekst = input("Podaj imię: ")
# print(tekst)
# Podaj imię: Radek
# Radek


# # napisac aplikację kalkulator
# # +
# a = float(input("podaj liczbę a: "))
# b = float(input("podaj liczbę b: "))
# print(float(a) + float(b))
# # podaj liczbę a: 6
# # podaj liczbę b: 2
# # 8.0

# napisac słownik pol-ang
pol_ang = {'pies': "dog", "kot": 'cat', "sowa": 'owl'}
print("Słowka: ", pol_ang.keys())
# Słowka:  dict_keys(['pies', 'kot', 'sowa'])

odp = input("Podaj słowko do przetłumaczenia: ")

print(f"""Tłuamczenie słowka: {odp.strip().casefold()}
to: {pol_ang.get(odp.strip().casefold(), "nie ma")}""")
# Podaj słowko do przetłumaczenia:  Kot
# Tłuamczenie słowka:  Kot
# to: cat
