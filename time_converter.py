# Кастомные ошибки
class TimeRangeError(Exception):
    pass

class TimeValueError(Exception):
    pass

# Программа
try:
    time = input("Введите время: ")
    raw_hours = time[0:2]
    raw_minutes = time[3:5]

    if not (raw_hours.isdigit() and raw_minutes.isdigit()):
        raise TimeValueError("Ошибка! Вы ввели неправильное значение.")

    hours = int(raw_hours)
    minutes = int(raw_minutes)

    if hours < 1 or hours > 23:
        raise TimeRangeError("Ошибка! Вы ввели неправильное время.")

    if minutes < 1 or minutes > 60:
        raise TimeRangeError("Ошибка! Вы ввели неправильное время.")

    user_minutes = (hours * 60) + minutes
    goal_minutes = 1440

    result_minutes = goal_minutes - user_minutes

    print(f"До 24:00 осталось {result_minutes // 60} часов, {result_minutes % 60} минут")
except TimeRangeError as e:
    print(e)
except TimeValueError as e:
    print(e)