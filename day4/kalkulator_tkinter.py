import tkinter as tk
from tkinter import messagebox


class Kalkulator:
    def __init__(self):
        self.okno = tk.Tk()
        self.okno.title("Kalkulator")
        self.okno.resizable(False, False)

        self.wyrazenie = ""

        self.wyswietlacz = tk.Entry(
            self.okno,
            font=("Arial", 20),
            justify="right",
            borderwidth=2,
            relief="groove",
        )
        self.wyswietlacz.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="ew")

        przyciski = [
            ("C", 1, 0), ("÷", 1, 3),
            ("7", 2, 0), ("8", 2, 1), ("9", 2, 2), ("×", 2, 3),
            ("4", 3, 0), ("5", 3, 1), ("6", 3, 2), ("-", 3, 3),
            ("1", 4, 0), ("2", 4, 1), ("3", 4, 2), ("+", 4, 3),
            ("0", 5, 0), (".", 5, 1), ("=", 5, 2),
        ]

        for tekst, row, column in przyciski:
            przycisk = tk.Button(
                self.okno,
                text=tekst,
                font=("Arial", 14),
                width=5,
                height=2,
                command=lambda znak=tekst: self.naciśnij(znak),
            )
            przycisk.grid(row=row, column=column, padx=3, pady=3)

        self.okno.bind("<Key>", self.obsluga_klawiatury)

    def aktualizuj_wyswietlacz(self):
        self.wyswietlacz.delete(0, tk.END)
        self.wyswietlacz.insert(0, self.wyrazenie)

    def naciśnij(self, znak):
        if znak == "C":
            self.wyrazenie = ""
            self.aktualizuj_wyswietlacz()
        elif znak == "=":
            self.oblicz()
        else:
            if znak == "×":
                znak = "*"
            elif znak == "÷":
                znak = "/"

            if not self.wyrazenie and znak in "*/":
                return

            self.wyrazenie += znak
            self.aktualizuj_wyswietlacz()

    def oblicz(self):
        if not self.wyrazenie:
            return

        try:
            wynik = eval(self.wyrazenie, {"__builtins__": {}}, {})
            if isinstance(wynik, float) and wynik.is_integer():
                wynik = int(wynik)

            self.wyrazenie = str(wynik)
            self.aktualizuj_wyswietlacz()
        except ZeroDivisionError:
            messagebox.showerror("Błąd", "Nie można dzielić przez zero")
            self.wyrazenie = ""
            self.aktualizuj_wyswietlacz()
        except (SyntaxError, NameError, TypeError):
            messagebox.showerror("Błąd", "Niepoprawne działanie")
            self.wyrazenie = ""
            self.aktualizuj_wyswietlacz()

    def obsluga_klawiatury(self, event):
        znak = event.char

        if znak in "0123456789.+-*/":
            self.naciśnij(znak)
        elif znak == "\r":
            self.oblicz()
        elif event.keysym == "Escape" or event.keysym == "BackSpace":
            if event.keysym == "Escape":
                self.naciśnij("C")
            else:
                self.wyrazenie = self.wyrazenie[:-1]
                self.aktualizuj_wyswietlacz()

    def uruchom(self):
        self.okno.mainloop()


if __name__ == "__main__":
    Kalkulator().uruchom()

