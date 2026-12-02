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

def all_args(*args, **kwargs):  # *values, **kwds
    print(args, kwargs)


all_args()
all_args(1)
all_args(1, 2)
all_args(1, 2, 3)
# () {}
# (1,) {}
# (1, 2) {}
# (1, 2, 3) {}

all_args(a=10)
all_args(a=10, b=20)
all_args(a=10, b=20, c=30)
all_args(a=10, b=20, c=30, name="Radek")
# () {'a': 10}
# () {'a': 10, 'b': 20}
# () {'a': 10, 'b': 20, 'c': 30}
# () {'a': 10, 'b': 20, 'c': 30, 'name': 'Radek'}
all_args(1, 2, 3, a=10)
# (1, 2, 3) {'a': 10}
