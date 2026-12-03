# hermetyzacja

class Car:
    """
    Klasa opisująca samochód
    """

    def __init__(self, model, year):
        """
        Metoda inicjalizująca
        :param model:
        :param year:
        """
        self.model = model
        self.year = year
        # name mangling
        # pole prywatne
        self.__predkosc = 0

    def gaz(self):
        self.__predkosc += 10

    def licznik(self):
        print(f"Prędkośc wynosi: {self.__predkosc} km/h")

    def hamuj(self):
        self.__predkosc -= 10
        self.__zmiana_biegu()

    def __zmiana_biegu(self):
        print("Zmień bieg")


car = Car("Opel Astra", 2026)
car.gaz()
car.gaz()
car.gaz()
car.gaz()
car.gaz()
# AttributeError: 'Car' object has no attribute '__predkosc'.
# Did you mean '._Car__predkosc' instead of '.__predkosc'?
# print(car.__predkosc)  # 50
car.licznik()  # Prędkośc wynosi: 50 km/h
car.__predkosc = 0
car.licznik()  # Prędkośc wynosi: 0 km/h -> Prędkośc wynosi: 50 km/h
car.hamuj()
car.hamuj()
car.hamuj()
car.hamuj()
car.hamuj()
car.licznik()  # Prędkośc wynosi: 0 km/h
# Prędkośc wynosi: 50 km/h
# Prędkośc wynosi: 50 km/h
# Zmień bieg
# Zmień bieg
# Zmień bieg
# Zmień bieg
# Zmień bieg
# Prędkośc wynosi: 0 km/h

# enkapsulacja - hermetyzacja i wystawianie metod do zapisu i odczytu (getter, setter)
