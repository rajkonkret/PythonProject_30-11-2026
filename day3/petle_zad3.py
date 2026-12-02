# while - pętla sterowan warunkiem

# pętla nieskonczona
# while True:
#     print("Komunikat !!!")

licznik = 0
while True:
    licznik += 1
    print("Komunikat 2 !!")
    if licznik > 10:
        break  # przerywa pętlę

print(50 * "-")
print(licznik)  # 11

licznik = 0
while licznik < 10:
    licznik += 1
    print("Komunikat 3 !!!")

my_list = [1, 5, 2, 3, 5, 4, 5, 5, 6, 5]

while 5 in my_list:
    my_list.remove(5)
print(my_list)  # [1, 2, 3, 4, 6]

my_list = [1, 5, 2, 3, 5, 4, 5, 5, 6, 5]
print(dict.fromkeys(my_list))
# {1: None, 5: None, 2: None, 3: None, 4: None, 6: None}
print(list(dict.fromkeys(my_list)))
# [1, 5, 2, 3, 4, 6] bez zmiany kolejnosci
