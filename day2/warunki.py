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
