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
