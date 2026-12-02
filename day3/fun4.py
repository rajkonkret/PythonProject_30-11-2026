# funkcja wewnętrzna, zagnieżdzona
# używane w dekoratorach
from xml.sax.saxutils import XMLFilterBase


def fun1():
    print("To jest fun1")

    def fun2():
        print("To jest fun2")

    # fun2() # wynik funkcji
    print(fun2)  # <function fun1.<locals>.fun2 at 0x0000028C8A6F7C10>
    return fun2  # zwraca adres funkcji, referencje


xFun = fun1()  # To jest fun1
print(xFun)  # <function fun1.<locals>.fun2 at 0x000002A859B37C10>
print(type(xFun))  # <class 'function'>

xFun()  # To jest fun2
xFun()  # To jest fun2
xFun()  # To jest fun2
xFun()  # To jest fun2
xFun()  # To jest fun2
xFun()  # To jest fun2
xFun()  # To jest fun2
xFun()  # To jest fun2
xFun()  # To jest fun2
