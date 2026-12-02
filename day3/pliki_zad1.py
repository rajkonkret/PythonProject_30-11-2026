# działania z plikami
# filehandler

# fh = open("test.log", "w")
# fh.write("1")
# fh.close()

# context manager
# with - context manager w pythonie
with open('test.log', "w") as file:
    file.write("Powitanie\n")

# file.write("")  # ValueError: I/O operation on closed file.
