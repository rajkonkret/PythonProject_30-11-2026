# AGENTS.md

## Cel projektu

To repozytorium zawiera zestaw przykładowych ćwiczeń z Pythona pogrupowanych według dni kursu. Katalogi `day1`, `day2`, `day3` i `day4` są samodzielnymi, prostymi skryptami demonstracyjnymi, a nie jednym ujednoliconym pakietem aplikacji.

## Struktura repozytorium

- `day1/` — podstawy: typy danych, formatowanie i pierwsze skrypty.
- `day2/` — instrukcje warunkowe, pętle, wyjątki i podstawowe typy kolekcji.
- `day3/` — funkcje, kalkulator konsolowy, pliki CSV i praca z wyjątkami.
- `day4/` — GUI, Flask, API, SQLite, SQLAlchemy, pandas i generowanie wykresów.
- `extras/` — materiały kursowe i dokumentacja pomocnicza.
- `main.py` — przykładowy skrypt startowy PyCharm.
- `requirements.txt` — lista pakietów wygenerowana przez `pip freeze`.
- `okno1.spec` — konfiguracja PyInstaller dla `day4/okno1.py`.

## Uruchamianie skryptów

Uruchamiaj skrypty z katalogu głównego projektu:

```powershell
python .\main.py
python .\day3\kalkulator.py
python .\day4\kalkulator_tkinter.py
python .\day4\okno1.py
python .\day4\flask_zad1.py
```

Tkinter jest częścią standardowej biblioteki Pythona. Projekt używa także Flask, requests, pandas, openpyxl, SQLAlchemy i matplotlib zdefiniowanych w `requirements.txt`.

## Instalacja zależności

```powershell
python -m pip install -r .\requirements.txt
```

Podczas dodawania nowej biblioteki zainstaluj ją w aktywnym środowisku i zaktualizuj `requirements.txt`:

```powershell
python -m pip freeze > .\requirements.txt
```

## Styl i konwencje

- Zachowuj formę małych, samodzielnych przykładów edukacyjnych.
- Używaj polskich nazw zmiennych i metod tam, gdzie pasują do istniejącego materiału, np. `wyrazenie`, `oblicz`, `wyswietlacz`.
- Większość skryptów używa top-level code lub klasy z metodą uruchamiającą aplikację.
- Nie przenoś kodu między katalogami bez wyraźnej potrzeby — pliki `day1`–`day4` mają ilustrować kolejne lekcje.
- Przy tworzeniu plików CSV używaj `newline=""` i bezpiecznie zamykaj zasoby przez `with open(...)` lub `try/finally`.
- Aplikacje SQLite używają modułu `sqlite3` oraz jawnego otwierania i zamykania połączenia.
- Przykłady API korzystają z `requests.get(...)` i odczytu odpowiedzi przez `response.json()`.
- Przykłady Flask definiują obiekt `app` na poziomie modułu i uruchamiają serwer przez `if __name__ == "__main__":`.

## Tkinter i kalkulator

- Tkinter importuj jako `import tkinter as tk` oraz jawnie importuj dodatkowe moduły, np. `from tkinter import messagebox`.
- Budowę głównego okna umieszczaj w klasie, a modelowanie widgetów wykonuj w `__init__`.
- Właściwą aplikację uruchamiaj przez metodę wywołującą `self.okno.mainloop()` i blok `if __name__ == "__main__":`.
- Używaj `grid(...)` do układu przycisków kalkulatora, tak jak w `day4/kalkulator_tkinter.py`.
- Obliczenia i operacje na wyrażeniu utrzymuj w oddzielnych metodach, np. `naciśnij`, `oblicz` i `aktualizuj_wyswietlacz`.
- Obsługę dzielenia przez zero i błędnych działań realizuj komunikatem `messagebox.showerror(...)` oraz resetem wyrażenia.
- Kalkulator `day4/kalkulator_tkinter.py` obecnie używa `eval(...)` dla prostych działań; przy rozszerzaniu wyrażenia preferuj własny parser lub moduł `ast` zamiast rozwijać niezabezpieczone `eval`.

## Przykładowe wzorce

- GUI: `day4/okno1.py` i `day4/kalkulator_tkinter.py`.
- API HTTP: `day4/api_nbp.py`.
- Flask: `day4/flask_zad1.py`.
- SQLite: `day4/baza1.py`, `day4/baza2.py` i `day4/baza3_orm.py`.
- CSV: `day3/csv_zad1.py`–`day3/csv_zad3.py`.
- Kalkulator konsolowy: `day3/kalkulator.py`.

## Budowanie plików EXE

PyInstaller buduje aplikacje okienkowe bez konsoli poleceniem:

```powershell
pyinstaller --onefile --noconsole .\day4\kalkulator_tkinter.py
pyinstaller --onefile --noconsole .\day4\okno1.py
```

Istniejąca konfiguracja `okno1.spec` wskazuje na `day4/okno1.py`. Wygenerowane katalogi `build/` i `dist/` oraz pliki wykonywalne traktuj jako artefakty, a nie źródło logiki aplikacji.

## Przed zakończeniem zmiany

- Zweryfikuj składnię każdego zmienionego pliku przez `python -m py_compile <ścieżka>`.
- Uruchom skrypt w terminalu, jeśli zmiana dotyczy funkcji wykonywanej bez GUI.
- Uruchom aplikację Tkinter lub Flask i sprawdź główny scenariusz, jeśli masz dostęp do graficznego środowiska.
- Nie zakładaj formalnego zestawu testów: repozytorium nie zawiera obecnie konfiguracji pytest/unittest ani katalogu testów.

