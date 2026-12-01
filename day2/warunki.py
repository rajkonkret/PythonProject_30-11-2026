# instrukcje warunkowe
# instrukcje sterowania przepływem programu

# if
# w zaleznosci od warunek (True lub False) wykonuje jeden lub drugi blok programu

odp = True

if odp: print("test")  # test

if odp:
    print("test")
    print("test")
# test
# test
print("Dalsze instrukcje")

# debugger - pozwala analizowac program linijka po linijce
# pułapka - miejsce wstrzymania programu
# odp = False
if odp:
    print("Brawo")
    print("Brawo")
    print("Brawo")
    print("Brawo")
    print("Brawo")
    print("Brawo")
    print("Brawo")

print("Ciąg dalszy")

odp = "Radek"
print(bool(odp))
if odp:
    print("Działa")
    # Działa

if odp == "Radek":
    print("Jestem Radek")
else:
    print("To nie jest Radek")
# Jestem Radek

odp = "Tomek"
if odp == "Radek":
    print("Jestem Radek")
elif odp == "Tomek":
    print("Jestem Tomek")
else:
    print("inny")
# Jestem Tomek

odp = 0
if odp:  # bool(odp) -> False
    print("True")
else:
    print("False -> Zero")
# False -> Zero

# pobieramy od uzytkownika lizbe od 0 do 100
# jesli wynik wynosi 90 i wiecej -> Bardzo dobry
# jesli od 60 do 89 -> egzamin zdany
# jesli ponizej 60 -> niezdany

# punkty = int(input("podaj liczbę punktów: "))
#
# if punkty >= 90:
#     print("Bardzo dobry")
# elif punkty >= 60:
#     print("Egzamin zdany")
# else:
#     print("Niezdany")

a = "Radek"
# jesli długosc tekstu wieksza niz 3 to wypisz:
# Długośc wynosi: ... i jest większa niz 3.

# ctrl /
if len(a) > 3:
    print(f"Długosc wynosi: {len(a)} i jest większa od 3.")
# Długosc wynosi: 5 i jest większa od 3.

n = len(a)
if n > 3:
    print(f"Długosc wynosi: {n} i jest większa od 3.")
# Długosc wynosi: 5 i jest większa od 3.

# operator morsa, walrus operator
if (n := len(a)) > 3:
    print(f"Długosc wynosi: {n} i jest większa od 3.")

# pobrac zarobki
# jesli zarobki mniejsze niz 10000 podatek 0%
# dla pozostałych podatek 90%
# wypisz obliczony podatek

# dodac podatek 20% dla przedziału 10000 do 39999
# dodac podatek 40% dla przedziału 40000 do 100000

# zarobki = int(input("Podaj zarobki: "))
#
# podatek = 0
# if zarobki < 10_000:
#     podatek = 0
# elif zarobki < 40_000:
#     podatek = 0.2
# elif zarobki <= 100_000:
#     podatek = 0.4
# else:
#     podatek = 0.9
#
# print(f"Podatek wynosi: {zarobki * podatek:.2f} pln.")
# # .2f - zakrągla do dwóch miejsc po przecinku

suma_zam = 150
if suma_zam > 100:
    rabat = 25
else:
    rabat = 0

print(f"Rabat wynosi: {rabat}")  # Rabat wynosi: 25

#  operator warunkowy
rabat = 25 if suma_zam > 100 else 0
print(f"Rabat wynosi: {rabat}")  # Rabat wynosi: 25

# napisac test z ...
# trzy pytania
# zliczanie punktów

# spam += 1    spam = spam + 1
# spam -= 1    spam = spam - 1
# spam *= 1    spam = spam * 1
# spam /= 1    spam = spam / 1
# spam %= 1    spam = spam % 1
# punkty = 0
# odp = input("Jaki Król jest na banknocie 200 zł: ")
# if odp.strip().casefold() == "Zygmunt".casefold():
#     print("Odpowiedz prawidłowa")
#     # punkty = punkty + 1
#     punkty += 1
# else:
#     print("Bład!!!")
#
# print("Punkty:", punkty)
#
# odp = input("Jaka drużyna wyrała Mundial 2026: ")
# if odp.strip().casefold() == "Hiszpania".casefold():
#     print("Odpowiedz prawidłowa")
#     # punkty = punkty + 1
#     punkty += 1
# else:
#     print("Bład!!!")
#
# print("Punkty:", punkty)
#
# odp = input("JAkie miasto jest stolicą Polski: ")
# if odp.strip().casefold() == "Warszawa".casefold():
#     print("Odpowiedz prawidłowa")
#     # punkty = punkty + 1
#     punkty += 1
# else:
#     print("Bład!!!")
#
# print("Punkty:", punkty)
# Jaki Król jest na banknocie 200 zł: Zygmunt
# Odpowiedz prawidłowa
# Punkty: 1
# Jaka drużyna wyrała Mundial 2026: Hiszpania
# Odpowiedz prawidłowa
# Punkty: 2
# JAkie miasto jest stolicą Polski: Warszawa
# Odpowiedz prawidłowa
# Punkty: 3
#
# Process finished with exit code 0

typ_systemu = 'email'
error_level = "error"

lista_b = []

if typ_systemu == "console":
    print("Stało się coś strasznego")
elif typ_systemu == "email":
    print("System email")

    if error_level == "error":
        lista_b.append("Krytyczny")
    elif error_level == "medium":
        lista_b.append("Ostrzeżenie")
    else:
        lista_b.append("Inny")
else:
    print("Inny")

print(lista_b)
# System email
# ['Krytyczny']
