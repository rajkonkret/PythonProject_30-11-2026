# funkcja - wydzielony fragment kodu, mozna wywołąć w dowolnym momencie
# funkcja musi byc najpierw zadekalrowana
# wywołąnie funkcji uruchamia funkcję

a = 6
b = 8


# funkcje niezwracjace wyniku
# deklaracja funkcji
def dodaj():
    print(a + b)


# wywołanie funkcji
dodaj()  # 14


def dodaj2(a, b):  # dwa obowiązkowe argumenty
    print(a + b)


# dodaj2() # TypeError: dodaj2() missing 2 required positional arguments: 'a' and 'b'
dodaj2(5, 8)  # 13


# ominiecie problemu braku przeciązania funkcji liczba argumentów
def odejmij(a, b, c=0):
    print(a - b - c)


# argumenty pozycyjne
odejmij(1, 2)  # -1
odejmij(1, 2, 3)  # -4

# argumenty po nazwie
odejmij(b=9, a=87)  # 78
odejmij(b=9, a=87, c=45)  # 33

# mieszany
odejmij(1, 2, c=89)  # -90

# odejmij(c=90, 1, 2)  # SyntaxError: positional argument follows keyword argument

# print(dodaj() + dodaj2(6, 9))
# TypeError: unsupported operand type(s) for +: 'NoneType' and 'NoneType'
