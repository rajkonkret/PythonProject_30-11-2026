class Human:
    """
    Klasa Human opisująca człowieka w Pythonie
    """

    def __init__(self, imie, wiek, wzrost, plec="k"):
        """
        Metoda inicjalizująca (konstruktor)
        :param imie:
        :param wiek:
        :param wzrost:
        :param plec:
        """
        self.imie = imie
        self.wiek = wiek
        self.wzrost = wzrost
        self.plec = plec

    def powitanie(self):
        print(f"Nazywam się: {self.imie}")  # cz1.imie

    # napisac metode ruszaj()
    # w zależności od płci
    # Ruszyłem w drogę
    # Ruszyłam w drogę

    def ruszaj(self):

        if self.plec == "m":
            print("Ruszyłem w drogę")
        else:
            print("Ruzyłam w drogę")

    def __str__(self):
        return f"{self.imie=} {self.wiek=} {self.plec=} {self.wzrost=}"


# cz1 = Human()
# TypeError: Human.__init__() missing 3 required positional arguments: 'imie', 'wiek', and 'wzrost'

cz1 = Human("Radek", 78, 189, "m")
