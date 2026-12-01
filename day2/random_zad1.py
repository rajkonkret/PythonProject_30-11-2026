import random

# działania na liczbach losowych
# Return random integer in range [a, b], including both end points.
print(random.randint(1, 100))  # od 1 do 100 int

print(random.randrange(1, 100))  # od 1 do 99
print(random.randrange(50))  # od 0 do 49

print(random.random())  # float 0.5993447435135727 od 0 do 0.999999
print(random.random() * 7)  # float 0.5993447435135727 od 0 do 6.999999

lista = ["Radek", "Tomek", "Zenek", "Ania", 'Kasia']
print(lista[random.randrange(len(lista))])  # "Zenek"

print(random.choice(lista))  # Radek

lista_kul = list(range(1, 50))  # od 1 do 49

kula = random.choice(lista_kul)
lista_kul.remove(kula)
print(kula)  # 11

print(random.choices(lista_kul, k=6))  # [23, 36, 27, 43, 23, 9] z powtórzeniami
print(random.sample(lista_kul, k=6))  # [6, 25, 41, 22, 47, 13] bez powtórzeń
print(random.sample(lista_kul, 6))  # [36, 5, 27, 18, 7, 31]
