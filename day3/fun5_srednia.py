# napisac funkcję obliczającą średnią ocen
# ma działać z dowolną liczbą argumentów
# ma obsłużyć błedy
# statistics - funkcje statystyczne np.: średnia, mediana
# dodac imię ucznia
import statistics


def srednia(name=None, *cyfry):  # dowolna liczbę elemntów przekazanych po pozycji
    print(cyfry)

    count = len(cyfry)

    suma = 0
    suma_p = sum(cyfry)
    try:
        for c in cyfry:
            suma += c

        avg = suma / count
        avg_p = suma_p / count
    except Exception as e:
        print("Bład:", e)
    else:
        print(f"Średnia dla ucznia {name} wynosi: {avg}")
        print(f"Średnia dla ucznia {name} wynosi: {avg_p}")
        print(f"Średnia dla ucznia {name} wynosi: {statistics.mean(cyfry)}")
    finally:
        print("Kolejny uczeń")


srednia("radek")
srednia("radek", 1)
srednia("radek", 1, 2)
# ()
# (1,)
# (1, 2)
