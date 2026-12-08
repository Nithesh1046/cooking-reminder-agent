from datetime import date , timedelta

today = date.today()
tomarrow=today + timedelta(days=1)
tomarrow_day=tomarrow.strftime('%A')

# print(today)
print(tomarrow_day)
# print(today.year)
# print(today.month)
# print(today.day)