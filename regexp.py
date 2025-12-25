# Регулярные выражения (Regular expressions) - это специальный язык
# с помощью которого можно искать определенный текст в общем тексте или
# заменить в нем что-то

# . - любой символ, кроме \n
# ^ - начало строки
# $ - конец строки
# {n} - ровно n повторений
# {n1, n2} - диапазон
# + - 1 или более повторений
# [] - набор выражений

# \d - любая цифра 0-9
# \D - все, кроме цифр
# \w - буква, цифра или _
# \W - все кроме \w
# \s - пробельный символ (пробел, таб и т.д.)
# \S - все кроме пробелов

import re

# re.search(pattern, строка) - ищет первое совпадение в строке по pattern
#                      0123456789
x = re.search(r"cat", "My cat is here")
print( x.span() ) # получаем диапазон совпадения

y1 = re.search(r"\d", "Привет я Куддусбек 70")
y2 = re.search(r"\d", "Привет я Умар его друг")
print(y1)
print(y2)

# re.match(pattern, строка) - проверяет начинается строка с pattern
z = re.match(r"Hello", "Hello world")
print(z)
# .match и .search вернут None если строка не удовлетворила pattern,
# иначе они возвращают объект re.Match

regex_tel = r"^\+996\s\(\d{3}\)\s\d{2}\s\d{2}\s\d{2}$"
z1 = re.match(regex_tel, "+996 (555) 12 34 56")
print(z1)

# .findall(pattern, строка) - Возвращает список всех совпадений
regex_only_nums = r"\d+"
v = re.findall(regex_only_nums, "Привет, мне 55 лет. Я живу в 333 квартире.")
print(v)

# .sub(pattern, подстрока, строка) - заменяет в строке текст на подстроку по
# шаблону
regex_sub = r"\s+"
v1 = re.sub(regex_sub, "_", "У меня есть 2 кошки и 15 собак")
print(v1)


# Проверка на email
regex_email = r"^[\w\.]+@[\w\.]+\.\w+$"
regex_password = r"^(?=.*[A-Za-z])(?=.*\d)(?=.*[\@\$\%\!\*\#\?\&\.\,])[A-Za-z\d\@\$\%\!\*\#\?\&\.\,]{8,}$"
user_email = input("Введите email: ")
user_password = input("Введите пароль: ")

if re.match(regex_email, user_email) and re.match(regex_password, user_password):
    print("Корректный email и пароль")
else:
    print("Некорректный email и пароль")