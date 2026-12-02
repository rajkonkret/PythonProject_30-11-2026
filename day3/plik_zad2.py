with open("test.log", "r") as f:
    lines = f.read()

print(lines)
# Nowe Dane
# Dodane
# Powitanie jeszcze jedno
# Nowe Dane
# Dodane
# Powitanie jeszcze jedno
# append - dopisanie
# append - dośpisanie

# https://pypi.org/project/chardet/
# pip install chardet
import chardet

# odczyt bunarny - rb
with open("test.log", "rb") as fh:
    raw_data = fh.read()

print(raw_data)
# b'Nowe Dane\r\nDodane\r\nPowitanie jeszcze jedno\r\nNowe Dane\r\nDodane\r\nPowitanie jeszcze jedno\r\nappend - dopisanie\r\nappend - do\xc5\x9bpisanie\r\n'

result = chardet.detect(raw_data)
print(result)
# {'encoding': 'utf-8', 'confidence': 0.8175384615384615, 'language': 'pl', 'mime_type': 'text/plain'}

encoding = result['encoding']
print("Kodowanie:", encoding)  # Kodowanie: utf-8

print(50 * "-")
print(raw_data.decode(encoding=encoding))
# --------------------------------------------------
# Nowe Dane
# Dodane
# Powitanie jeszcze jedno
# Nowe Dane
# Dodane
# Powitanie jeszcze jedno
# append - dopisanie
# append - dośpisanie
