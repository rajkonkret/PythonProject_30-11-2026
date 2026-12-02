# dane nazwane, keywords

def connect(**opcje):  # dowolna ilosc arg po nawie
    print(opcje)
    print(type(opcje))  # <class 'dict'>
    name = opcje.get('name')
    print(name)


connect()
connect(a=10)  # {'a': 10}
connect(a=10, b=89, name="Tomek")
# {'a': 10, 'b': 89, 'name': 'Tomek'}
# <class 'dict'>
# Tomek
