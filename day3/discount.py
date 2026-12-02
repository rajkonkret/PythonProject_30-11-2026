# calendar, dateutils, datetime
from datetime import date, datetime, timedelta

today = date.today()
print(today)  # 2026-12-02

time = datetime.now()
print(time)  # 2026-12-02 11:03:20.516424

print(type(today))  # <class 'datetime.date'>
print(type(time))  # <class 'datetime.datetime'>

print(today.day)  # 2
# Monday is 1 and Sunday is 7.
# isoweekday() == 3, a Wednesday.
print(today.isoweekday())  # 3
# Return day of the week, where Monday == 0 ... Sunday == 6.
print(today.weekday())  # 2

# formatowanie dat
print(today.strftime("%A"))  # Wednesday

# 2/12/2026
formated_date = datetime.now().strftime("%d/%m/%Y")
print(formated_date.removeprefix("0"))  # 2/12/2026
print(type(formated_date))  # <class 'str'>

object_date = datetime.now().strptime("2/12/2026", "%d/%m/%Y")
print(object_date)  # 2026-12-02 00:00:00
print(type(object_date))  # <class 'datetime.datetime'>
# days=0, seconds=0, microseconds=0,
#                 milliseconds=0, minutes=0, hours=0, weeks=0
tomorrow = today + timedelta(days=1)
print(tomorrow)  # 2026-12-03

products = [
    {"sku": 1, "exp_date": today, "price": 100},
    {"sku": 2, "exp_date": today, "price": 100},
    {"sku": 3, "exp_date": tomorrow, "price": 100},
    {"sku": 4, "exp_date": today, "price": 100},
    {"sku": 5, "exp_date": tomorrow, "price": 100},
    {"sku": 6, "exp_date": today, "price": 100},
]

for i in products:
    # print(i)  # {'sku': 1, 'exp_date': datetime.date(2026, 12, 2), 'price': 100}
    # print(i['exp_date'])  # 2026-12-02

    # if i['exp_date'] == today:
    #     pass

    if i['exp_date'] != today:
        continue  # weż kolejny element  i rozpocznij pętle od początku

    i['price'] *= 0.6

    print(f"""
Price for sku: {i['sku']}
is now: {i['price']}
""")
# Price for sku: 1
# is now: 60.0
#
#
# Price for sku: 2
# is now: 60.0
#
#
# Price for sku: 4
# is now: 60.0
#
#
# Price for sku: 6
# is now: 60.0
