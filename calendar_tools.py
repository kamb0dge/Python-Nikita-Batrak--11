from datetime import datetime


class UkrainianCalendar:

    def get_holiday_list(self):
        return [
            "Новий рік",
            "Різдво Христове",
            "Міжнародний жіночий день",
            "День Конституції України",
            "День Незалежності України",
            "Різдво (25 грудня)"
        ]

    def is_working_day(self, date):
        day = datetime.strptime(
            date,
            "%Y-%m-%d"
        ).weekday()

        return day < 5
