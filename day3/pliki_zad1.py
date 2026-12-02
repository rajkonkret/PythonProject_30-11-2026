# działania z plikami
# filehandler

# fh = open("test.log", "w",  encoding="utf-8")
# fh.write("1")
# fh.close()

# context manager
# with - context manager w pythonie
with open('test.log', "w", encoding="utf-8") as file:
    file.write("Powitanie\n")
    file.write("Powitanie jeszcze jedno\n")

# file.write("")  # ValueError: I/O operation on closed file.

# # x -FileExistsError: [Errno 17] File exists: 'test.log'
# with open('test.log', "x",  encoding="utf-8") as file:
#     file.write("Powitanie\n")
#     file.write("Powitanie jeszcze jedno\n")

with open('test.log', "w", encoding="utf-8") as file:
    file.write("Nowe Dane\n")
    file.write("Dodane\n")
    file.write("Powitanie jeszcze jedno\n")

# a  - append
with open('test.log', "a", encoding="utf-8") as file:
    file.write("Nowe Dane\n")
    file.write("Dodane\n")
    file.write("Powitanie jeszcze jedno\n")
    file.write("append - dopisanie\n")
    file.write("append - dośpisanie\n")

with open("test.log", "r", encoding="utf-8") as f:
    lines = f.read()

print(lines)
