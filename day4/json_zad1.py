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

# https://docs.python.org/3.15/builtins/functions.html#open
# beautify
with open('nasze_dany_b.json', "w") as f:
    json.dump(person_dict, f, indent=4)
# {
#     "name": "Radek",
#     "age": 40,
#     "czy_pali": null
# }

with open('nasze_dany_sort.json', "w") as f:
    json.dump(person_dict, f, indent=4, sort_keys=True)
# {
#     "age": 40,
#     "czy_pali": null,
#     "name": "Radek"
# }

# odczyt
with open('nasze_dany_b.json', "r") as file:
    data = json.load(file)

print(data)  # {'name': 'Radek', 'age': 40, 'czy_pali': None}
print(type(data))  # <class 'dict'>

# zamiana słownika na json (tekst)
json_text = json.dumps(data)
print(json_text)
print(type(json_text))
# {"name": "Radek", "age": 40, "czy_pali": null}
# <class 'str'>

# zamiana jsona na słownik
dict_json = json.loads(json_text)
print(type(dict_json))
print(dict_json)  # <class 'dict'>
# {'name': 'Radek', 'age': 40, 'czy_pali': None}

print("Imię pacjenta:", dict_json['name'])  # Imię pacjenta: Radek
print("Imię pacjenta:", dict_json.get('name'))  # Imię pacjenta: Radek
