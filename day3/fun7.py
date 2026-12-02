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

all_param(a=1, b=2, c=3, d=4)
# a=1, b=2
# c=3, d=4
