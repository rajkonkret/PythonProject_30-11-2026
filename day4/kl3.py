class Ptak:
    """
    Klasa Ptak opisująca ptaka w Pythonie
    """

    def __init__(self, gatunek, szybkosc):
        """
        Metoda inicjalizująca
        :param gatunek:
        :param szybkosc:
        """
        self.gatunek = gatunek
        self.szybkosc = szybkosc

    def latam(self):
        print("Tu", self.gatunek, "Lecę z szybkością:", self.szybkosc)


class Kura(Ptak):
    """
    Klasa Kura dziedziczy po klasie Ptak
    """

    def __init__(self, gatunek):
        # musimy wywołąc konstruktor klasy nadrzędnej
        # super() - klasa nadrzędna
        super().__init__(gatunek, 0)

    def latam(self):
        print("Tu", self.gatunek, "Ja nie latam")


class Orzel(Ptak):
    """
    Klasa Orzel dziedziczy po klasie Ptak
    """


or1 = Ptak("Orzeł", 50)
or1.latam()  # Tu Orzeł Lecę z szybkością: 50

kur1 = Ptak("Kura", 0)
kur1.latam()  # Tu Kura Lecę z szybkością: 0

kur2 = Kura("Kura zielononóżka")
kur2.latam()
# Tu Kura zielononóżka Ja nie latam

or2 = Orzel("Bielik", 51)
or2.latam()
# Tu Kura zielononóżka Ja nie latam
# Tu Bielik Lecę z szybkością: 51
