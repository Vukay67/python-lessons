# Исключения(Exceptions) - это ошибки в Python-коде
# Traceback - сообщение об ошибке, которое мы видим в терминале

# Исключения можно обработать с помощью конструкции try... except
# try:
#   ...код, в котором МОГУТ быть ошибки
# except ТипОшибки:
#   ...код
# else:
#   ...код, который сработает ЕСЛИ не было ошибок
# finally:
#   ...код, который сработает в ЛЮБОМ случае

# raise ТипОшибки("сообщение об ошибке") - вызвать ошибку в коде

# class НазваниеОшибки(Exception):
#   pass

class InputRangeError(Exception):
    pass

try:
    x = int(input("Введите число: "))
    y = int(input("Введите число: "))

    if (x < 1 or x > 5) or (y < 1 or y > 5):
        raise InputRangeError("Вы не можете вводить числа больше 5 и меньше 1")

    print(x / y)
#                 as переменная   
except ValueError:
    print("Вы не можете написать число. Запустите программу еще раз.")
except InputRangeError as message:
    print(message)
except ZeroDivisionError:
    print("Вы не можете делить на ноль. Запустите программу еще раз.")
else:
    print("Отчет: код сработал без ошибок")
finally:
    print("Отчет: программа завершена")