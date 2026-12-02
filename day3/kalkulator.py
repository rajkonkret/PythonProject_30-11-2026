# napisac aplikację kalkulator
# while True
# menu z opcjami
# wyświetlić łądnie wynik 5 * 8 = 40
# obsłużyc wyjatki
while True:

    print(f"""
1. Dodawanie
5. Koniec
""")
    odp = input("Podaj opcję z menu: ")

    # if odp == '5':
    #     break

    if odp not in ['1']:
        break

    try:
        a = float(input("Podaj pierwszą liczbę:"))
        b = float(input("Podaj drugą liczbę:"))

        if odp == '1':
            print(f"Dodawanie {a} + {b} = {a + b}")
        elif odp == '2':
            pass
        else:
            print("Błędna operacja")

    except Exception as e:
        print("Bład:", a)
