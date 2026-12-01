# wyjątki - błedy wykonywania programu

# print(5 / 0)
# Traceback (most recent call last):
#   File "C:\Users\CSComarch\PycharmProjects\PythonProject_30-11-2026\day2\wyjatki.py", line 3, in <module>
#     print(5 / 0)
#           ~~^~~
# ZeroDivisionError: division by zero
#
# Process finished with exit code 1

# obsługa wyjątków
try:
    # print(5 / 0)
    # int("Q")
    # print(2 + "Anna")

    # raise KeyError("Bład klucza w słowniku")
    wynik = 90 / 3
except ZeroDivisionError:
    print("Nie dziel przez zero")
except ValueError:
    print("Bład wartości")
except TypeError:
    print("Błąd typu")
except Exception as e:
    print("Bład:", e)
else:  # tylko gdy nie ma błędu
    print("Wynik:", wynik)
finally:  # wykona się zawsze
    print("Następna osoba")
print("Dalsza częśc")

# Bład: 'Bład klucza w słowniku'
# Dalsza częśc
