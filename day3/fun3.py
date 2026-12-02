a = 10
b = 10


def dodaj():
    a = 7  # zmienne lokalne
    b = 8
    print(a + b)


def dodaj2():
    print(a + b)


def dodaj3():
    global a  # uzyj globalnego a
    a = 7
    b = 90
    print(a + b)
    c = a + b


print(f"Zmienna a z góry(globalna) {a}")  # Zmienna a z góry(globalna) 10
dodaj()  # 15
print(f"Zmienna a z góry(globalna) {a}")  # Zmienna a z góry(globalna) 10
dodaj2()  # 20
print(f"Zmienna a z góry(globalna) {a}")  # Zmienna a z góry(globalna) 10
dodaj3()  # 97
print(f"Zmienna a z góry(globalna) {a}")  # Zmienna a z góry(globalna) 7
# print(c) # NameError: name 'c' is not defined
dodaj2()  # 17
