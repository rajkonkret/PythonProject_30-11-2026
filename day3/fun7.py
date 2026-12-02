def all_param(a, b, /, c=42, d=356):
    print(f"{a=}, {b=}")
    print(f"{c=}, {d=}")


all_param(1, 2)
all_param(1, 2, 3, 4)
# a=1, b=2
# c=42, d=356
# a=1, b=2
# c=3, d=4

all_param(1, 2, d=456)
# a=1, b=2
# c=42, d=456

all_param(1, 2, c=8, d=9)
# a=1, b=2
# c=8, d=9

# TypeError: all_param() got some positional-only arguments passed as keyword arguments: 'a, b'
# / oddziela argumenty  pozycyjne od pozostałych
# all_param(a=1, b=2, c=3, d=4)
all_param(1, 2, c=3, d=4)


# a=1, b=2
# c=3, d=4

def all_param_full(name, a, /, c=42, *args, d=67, **kwargs):
    print(f"{a=}, {name=}")
    print(f"{c=}, {d=}")
    print(f"{args=}")
    print(f"{kwargs=}")


all_param_full("Radek", 2)  # a=2, name='Radek'
all_param_full("Radek", 2, 3)  # a=2, name='Radek'
all_param_full("Radek", 2, c=3)  # a=2, name='Radek'
# a=2, name='Radek'
# c=3, d=67
all_param_full("Radek", 2, 3, 4, 4, 5, 6, 7, 8, 9)  # args=(4, 4, 5, 6, 7, 8, 9)
all_param_full("Radek", 2, 3, 4, 4, 5, 6, 7, 8, 9, d=890)  # c=3, d=890
all_param_full("Radek", 2, 3, 4, 4, 5, 6, 7, 8, 9, d=890, z=100)  # kwargs={'z': 100}
all_param_full("Radek", 2, 3, 4, 4, 5, 6, 7, 8, 9, d=890, z=100, name="Tomek")
# kwargs={'z': 100, 'name': 'Tomek'}
