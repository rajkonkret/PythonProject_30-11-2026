from time import process_time

tekst = "Witaj Świecie"

print(tekst)
print(type(tekst))
# Witaj Świecie
# <class 'str'>

# teksty są niemutowalne
# Return a copy of the string converted to uppercase.
tekst.upper()  # zamiana na duże litery
print(tekst)

print(tekst.upper())  # WITAJ ŚWIECIE
tekst_upper = tekst.upper()
print(tekst_upper)
print(tekst_upper)
print(tekst_upper)
print(tekst_upper)
# WITAJ ŚWIECIE
# WITAJ ŚWIECIE
# WITAJ ŚWIECIE
# WITAJ ŚWIECIE

# lower, title, capitalize
print(tekst.lower())  # witaj świecie
print(tekst.title())  # Witaj Świecie
print(tekst.capitalize())  # Witaj świecie

print(tekst)
print(len(tekst))  # długosc 13

# Witaj Świecie
# 0123456789... indeks, numerowanie od zera

print(tekst[1])
print(tekst[3])
print(tekst[7])
# i
# a
# w

print(tekst.index("a"))  # index 3
print(tekst.count("e"))  # wystepuje 2 razy
print(tekst.index("e"))  # index numer 9, pierwszy z lewej

print(tekst.index("w"))  # index 7
print(tekst.lower().count("w"))  # wystepuje 2 razy

# Witaj Świecie
# 0123456789... indeks, numerowanie od zera

print(tekst.count("j", 0, 4))  # wystepuj 0 razy, z prawej nie bierze pod uwage -> 0123
print(tekst.count("j", 5, 9))  # wystepuj 0 razy, z prawej nie bierze pod uwage -> 5678

print(tekst.count("a", 3, 4))  # wystepuje 1 raz

print(tekst.removeprefix("Witaj"))  # " Świecie"
print(tekst.removesuffix("Świecie"))  # "Witaj "

# strip() - usunięcie białych znaków, spacje z przodu i z tyłu
print(tekst.removesuffix("Świecie").strip())  # "Witaj"

encode_s = tekst.encode("utf-8")
print(encode_s)  # b'Witaj \xc5\x9awiecie'
print(type(encode_s))  # <class 'bytes'>
print(encode_s.decode('utf-8'))  # Witaj Świecie
# \xc5\x9a - kod "Ś" w unicode, szesnatkowo

imie = "Radek"

# "Mam na imię ... ."
print("Mam na imię " + str(imie) + ".")  # Mam na imię Radek.

print("Mam na imię", imie, ".")  # Mam na imię Radek .
print("Mam na imię", imie, "\b.")  # Mam na imię Radek.
# \b - backspace

# f-string - wstzrykiwanie zawartości zmiennej do tekstu
tekst_format = f"Mam na imię {imie}."
print(tekst_format)  # Mam na imię Radek.

tekst_format = f"\tMam na imię {imie}.\n Lubię Pythona"
print(tekst_format)
# \t - tabulator
# \n - nowa linia
# "	 Mam na imię Radek.
#  Lubię Pythona"

print(f"""
    Mam na imię {imie}
i lubię Pythona.
""")

# "    Mam na imię Radek
# i lubię Pythona."

#
"""
Komentarz
    wielolinijkowy - dokumentacja"""

print(print.__doc__)
#   sep
#     string inserted between values, default a space.
#   end
#     string appended after the last value, default a newline.
#   file
#     a file-like object (stream); defaults to the current sys.stdout.
#   flush
#     whether to forcibly flush the stream.

print("Imie:", imie)  # Imie: Radek
print("Imie:", imie, sep="_ _")  # Imie:_ _Radek

print("Radek", end="--")
print("Tomek")  # Radek--Tomek
print("Kolejna linia")  # Kolejna linia

starszy = "Witaj %s"  # %s - str
print(starszy % imie)  # %s -> imie, Witaj Radek

# zabraniam uzywać
print("Witaj {}".format("Radek"))  # Witaj Radek
