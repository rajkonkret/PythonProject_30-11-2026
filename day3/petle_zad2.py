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
