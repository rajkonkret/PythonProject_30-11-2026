# https://peps.python.org/pep-0008/
# lower_case_with_underscores -> snake_case
# ctrl alt l - formatowanie kodu
# PEP8

print('Hello World')
print('Hello World')
print('Hello World')  # wypisz/wydrukuj
# Hello World
# Hello World
# Hello World

print("Radek")  # Radek

# ctrl / - komentarz
# print('Radek")
#   File "C:\Users\CSComarch\PycharmProjects\PythonProject_30-11-2026\day1\pierwszy.py", line 15
#     print('Radek")
#           ^
# SyntaxError: unterminated string literal (detected at line 15)
#
# Process finished with exit code 1
print("Dalsza część")

print("Radek")
print("Radek")
print("Radek")
print("Radek")
print("Radek")
print("Radek")
print("Radek")
print("Radek")
print("Radek")
# ctrl d - powielanie linijek

# type() - sprawdzanie typu
print(type("Radek"))  # <class 'str'>, dane tekstowe

print("38" + "90")  # 3890, konkatenacja, łączenie tekstów
print("Radek" + "1")  # Radek1

print(38 + 90)  # 128
print(type(38))  # <class 'int'>, liczby całkowite

import sys

print(sys.int_info)
# sys.int_info(bits_per_digit=30, sizeof_digit=4,
# default_max_str_digits=4300, str_digits_check_threshold=640)
