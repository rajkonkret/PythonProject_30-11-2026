# działania z plikami
# filehandler

# fh = open("test.log", "w")
# fh.write("1")
# fh.close()

# context manager
# with - context manager w pythonie
with open('test.log', "w") as file:
    file.write("Powitanie\n")
    file.write("Powitanie jeszcze jedno\n")

# file.write("")  # ValueError: I/O operation on closed file.

# # x -FileExistsError: [Errno 17] File exists: 'test.log'
# with open('test.log', "x") as file:
#     file.write("Powitanie\n")
#     file.write("Powitanie jeszcze jedno\n")

with open('test.log', "w") as file:
    file.write("Nowe Dane\n")
    file.write("Dodane\n")
    file.write("Powitanie jeszcze jedno\n")

# a  - append
with open('test.log', "a") as file:
    file.write("Nowe Dane\n")
    file.write("Dodane\n")
    file.write("Powitanie jeszcze jedno\n")
    file.write("append - dopisanie\n")
