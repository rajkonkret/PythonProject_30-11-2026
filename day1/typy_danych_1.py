import sys
from enum import Flag

wiek = 47  # int
rok = 2026  # int
temp = 36.6  # float
temp2 = 36, 6  # <class 'tuple'>, krotka
print(type(temp2))

print(wiek + rok)
print(wiek - rok)
print(wiek * rok)
# 2073
# -1979
# 95222

print(rok / wiek)  # 43.1063829787234 -> float
print(rok // wiek)  # 43 - część całkowita

print(rok % wiek)  # 5, reszta z dzielenia, modulo
print(2026 - 43 * 47)  # 5

print(10 % 3)  # wynik, reszta 1

print(wiek ** rok)  # potęgowanie

print(len(str(wiek ** rok)))  # długość 3388
# print(len(str(wiek ** rok ** 2)))  # długość 3388
# ValueError: Exceeds the limit (4300 digits) for integer string conversion;
# use sys.set_int_max_str_digits() to increase the limit

print(54 - 5 * 43 + 4 / 2 + 4 / 2)  # -157.0
print(54 - 5 * 43 + (4 / 2 + 4) / 2)  # -158.0

# problem zaokrąglenia
print(0.2 + 0.8)  # 1.0
print(0.2 + 0.7)  # 0.8999999999999999
print(0.2 + 0.1)  # 0.30000000000000004
a = 0.2 + 0.7
print(f"{a:.4f}")  # 0.9000
# For example, in a floating-point arithmetic with five base-ten digits,
# the sum 12.345 + 1.0001 = 13.3451 might be rounded to 13.345.

# decimal() - pozwala ominąc problem zaokrąglenia
print(sys.float_info)
# sys.float_info(max=1.7976931348623157e+308,
# max_exp=1024, max_10_exp=308,
# min=2.2250738585072014e-308,
# min_exp=-1021, min_10_exp=-307,
# dig=15, mant_dig=53, epsilon=2.220446049250313e-16, radix=2, rounds=1)

# typ logiczny
# prawda, fałsz
# True, False
# 1, 0

czy_znasz_pythona = True
print(czy_znasz_pythona)  # True
print(type(czy_znasz_pythona))  # <class 'bool'>, boolean, logiczny

print(int(True))  # 1
print(int(False))  # 0

# bool()
print(bool(1))  # True
print(bool(0))  # False

print(bool(100))  # True
print(bool(-100))  # True

print(bool("Radek"))  # True
print(bool(""))  # False

print(bool("0"))  # True

print(None)  # null, stan nieokreślony, nie wiem
print(bool(None))  # False

# operacje logiczne
print(49 * "-")

# and - i
print(True and True)
print(True and False)
print(False and True)
print(False and False)

# -------------------------------------------------
# True
# False
# False
# False
print(49 * "-")

# or - lub
print(True or True)
print(True or False)
print(False or True)
print(False or False)
# -------------------------------------------------
# True
# True
# True
# False

print(49 * "-")
# not - negacja

print(not True)  # False
print(not False)  # True

a = 6
b = 9

print(f"Porównanie {a} > {b} = {a > b}")
print(f"Porównanie {a} < {b} = {a < b}")
print(f"Porównanie {a} >= {b} = {a >= b}")
print(f"Porównanie {a} <= {b} = {a <= b}")
# enable ligatures
# Porównanie 6 > 9 = False
# Porównanie 6 < 9 = True
# Porównanie 6 >= 9 = False
# Porównanie 6 <= 9 = True

print(f"Porównanie {a <= b = }")  # Porównanie a <= b = True
print(f"{a=}")  # a=6
print(f"a={a}")  # a=6

print(f"Porównanie {a} == {b} = {a == b}")  # czy róWne, Porównanie 6 == 9 = False
print(f"Porównanie {a} != {b} = {a != b}")  # czy róŻne, Porównanie 6 != 9 = True
