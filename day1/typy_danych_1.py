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
