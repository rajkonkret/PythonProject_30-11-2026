# REST API (Representational State Transfer) pozwala aplikacjom wymieniać dane przez protokół HTTP
# jako zasoby (np. użytkowników, produkty, zamówienia) identyfikowane adresami URL.
# Klient wysyła żądanie (request) na wybrany adres URL z określoną metodą HTTP,
# a serwer przetwarza je i zwraca odpowiedź (response), najczęściej w formacie JSON
#
# Najważniejsze metody HTTP
#
# • GET – pobiera dane zasobu (np. listę produktów lub jeden rekord) bez ich modyfikacji.
# • POST – tworzy nowy zasób na serwerze.
# • PUT – zastępuje wskazany zasób nowymi danymi.
# • PATCH – aktualizuje tylko wybrane pola istniejącego zasobu.
# • DELETE – usuwa wskazany zasób.
# https://github.com/public-apis/public-apis

# klient http
# niquests, httpx
import requests

# pip install requests

url = "https://api.nbp.pl/api/exchangerates/rates/a/chf/"

response = requests.get(url)
print(response)  # <Response [200]>
# https://pl.wikipedia.org/wiki/Kod_odpowiedzi_HTTP
# 200 ok
# 3xx - warningi, przekierowanie
# 4xx - 404 brak strony, 400 Bad Request
# 5xx - 500 Internal Server Error - po stronie serwera
print(response.text)

data = response.json()  # zamiana na słownik
print(data)
# {'table': 'A', 'currency': 'frank szwajcarski', 'code': 'CHF',
# 'rates': [{'no': '235/A/NBP/2026', 'effectiveDate': '2026-12-03', 'mid': 4.8346}]}
print(type(data))  # <class 'dict'>
# nazwa waluty, kod, kurs
print("Waluta:", data['currency'])  # Waluta: frank szwajcarski
print("Kod waluty:", data['code'])  # Kod waluty: CHF
print("Kurs:", data['rates'][0]['mid'])  # Kurs: 4.8346
