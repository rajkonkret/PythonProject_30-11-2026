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

    # dopisac metody wypisz_wiek(), wypisz_wzrost()
    def wypisz_wiek(self):
        print(f"Mam {self.wiek} lat.")  # cz1.imie

    def wypisz_wzrost(self):
        print(f"Mam  {self.wzrost} cm wzrostu.")  # cz1.imie

    def __str__(self):
        return f"{self.imie=} {self.wiek=} {self.plec=} {self.wzrost=}"


# cz1 = Human()
# TypeError: Human.__init__() missing 3 required positional arguments: 'imie', 'wiek', and 'wzrost'

cz1 = Human("Radek", 78, 189, "m")
print(cz1)
# self.imie='Radek' self.wiek=78 self.plec='m' self.wzrost=189

cz1.powitanie()
cz1.ruszaj()
# Nazywam się: Radek
# Ruszyłem w drogę

cz2 = Human("Anna", 45, 167)
print(cz2)
cz2.powitanie()
cz2.ruszaj()
# self.imie='Anna' self.wiek=45 self.plec='k' self.wzrost=167
# Nazywam się: Anna
# Ruzyłam w drogę

cz1.wypisz_wiek()
cz1.wypisz_wzrost()

cz2.wypisz_wiek()
cz2.wypisz_wzrost()
# Mam 78 lat.
# Mam  189 cm wzrostu.
# Mam 45 lat.
# Mam  167 cm wzrostu.
