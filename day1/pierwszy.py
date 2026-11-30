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

# print("29" + 90)  # TypeError: can only concatenate str (not "int") to str

# rzutowanie
# int(), str()
print(int("39") + int(30))  # 69

print(168 * "39")  # 393939393939393939393939393939393939393939393939...
print(168 * 39)  # 6552

print(int(168) + int(39))  # 207

# zmienna - pudełko na dane

name = "Radek"
print(name)  # Radek
print(type(name))  # <class 'str'>

# typowanie dynamiczne
age = 56
print(type(age))
print(age)
# <class 'int'>
# 56

age = "Radek"
print(type(age))
print(age)
# <class 'str'>
# Radek

# print(age + 1)  # TypeError: can only concatenate str (not "int") to str

# hint
name: str = "Radek"
print(type(name))
print(name)  # Radek

name = 90
print(name)  # 90

# mypy, pyright, ruff
# pip - menadzer pakietów
# pip install mypy
# pip list - lista pakietów
# mypy .\day1\pierwszy.py
# (.venv) PS C:\Users\CSComarch\PycharmProjects\PythonProject_30-11-2026> mypy .\day1\pierwszy.py
# day1\pierwszy.py:75: error: Incompatible types in assignment (expression has type "str", variable has type "int")  [assignment]
# day1\pierwszy.py:84: error: Name "name" already defined on line 64  [no-redef]
# day1\pierwszy.py:88: error: Incompatible types in assignment (expression has type "int", variable has type "str")  [assignment]
# Found 3 errors in 1 file (checked 1 source file)
# (.venv) PS C:\Users\CSComarch\PycharmProjects\PythonProject_30-11-2026>
