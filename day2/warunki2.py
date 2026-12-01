# od pythona 3.10
# match case

lista = []
lang = input("Podaj znany Ci jęyk programowania:")

match lang.strip().casefold():
    case "python":
        lista.append("Znam Pythona")
    case "java":
        lista.append("Znam Jave")
    case _:  # odpowiednik else
        print("inny")

print(lista)
# Podaj znany Ci jęyk programowania:python
# ['Znam Pythona']
#
# Process finished with exit code 0

lista = [1, 2, 3]
# lista = [1, 2, 3, 4] Złe dane

match lista:
    case [a, b, c]:
        print(a, b, c)  # 1 2 3
    case _:
        print("Złe dane")
