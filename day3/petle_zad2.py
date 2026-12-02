dictionary = {'imie': "Radek", "nazwisko": "Kowalski"}

# klucze, wartosci, pary

# wypisze klucze
for i in dictionary:
    print(i)
# imie
# nazwisko

for i in dictionary.keys():
    print(i)
# imie
# nazwisko

# wartości
for i in dictionary.values():
    print(i)
# Radek
# Kowalski

# pary
for i in dictionary.items():
    print(i)

for k, v in dictionary.items():
    print(k, "<=>", v)

for k, v in dictionary.items():
    print(k, v, sep=" <=> ")
# imie <=> Radek
# nazwisko <=> Kowalski

# ang_pol
pol_ang = {'pies': "dog", "kot": 'cat', "sowa": 'owl'}

ang_pol = {}

for k, v in pol_ang.items():
    ang_pol[v] = k
print(ang_pol)
# {'dog': 'pies', 'cat': 'kot', 'owl': 'sowa'}

# dict comprehensions
print({v: k for k, v in pol_ang.items()})
# {'dog': 'pies', 'cat': 'kot', 'owl': 'sowa'}
