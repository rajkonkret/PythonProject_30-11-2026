# #
# {
#   "imię" :  "John" ,
#   "nazwisko"  :  "Smith",
#   "age" : null
# }
#  json - dane typu para klucz wartość
# typ wymiany danych klient serwer
# odpowiednikiem jsona w pythonie jest słownik
# None -> null
#  zawsze podwójny cudzysłów

# orjson
import json

person_dict = {'name': 'Radek', 'age': 40, 'czy_pali': None}
print(type(person_dict))  # <class 'dict'>
print(person_dict)  # {'name': 'Radek', 'age': 40, 'czy_pali': None}

# zapis danych jako json
with open('nasze_dany.json', "w") as f:
    json.dump(person_dict, f)
# {"name": "Radek", "age": 40, "czy_pali": null}
