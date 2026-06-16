from calendar_tools import UkrainianCalendar


calendar = UkrainianCalendar()

print("Свята України:")

for holiday in calendar.get_holiday_list():
    print("-", holiday)

date = input(
    "\nВведіть дату (YYYY-MM-DD): "
)

if calendar.is_working_day(date):
    print("Робочий день")
else:
    print("Вихідний день")