# Встроенные модули - это набор готовых функций и переменных, которые
# подготовили разработчики Python

# import название_модуля
# from название_модуля import определенная_функция_или_переменная
# import название_модуля as новое_название

# Модуль random. Позволяет рандомизировать.
import random
# from random import randint
# import random as rn

# .randint(a, b)
x = random.randint(1, 10)
print( x )

# .choice(список) - выбор случайного элемента из списка
rps = ['Камень', 'Ножницы', 'Бумага']
x = random.choice(rps)

print(x)

# Почти такой же как randint но можно добавить шаг
x = random.randrange(1, 11, 2)
print(x)

# Модуль time
# .sleep(секунды) - делает задержку в программе

import time

# print("СТАРТ ПРОГРАММЫ")
# time.sleep(1)
# print(1)
# time.sleep(1)
# print(2)
# time.sleep(1)
# print(3)
# print("КОНЕЦ ПРОГРАММЫ")

# string
import string

print( string.ascii_letters )
print( string.hexdigits )
print( string.punctuation )

# os
import os

# for i in range(1, 6):
#     os.mkdir(f'./casino-{i}')

print( os.cpu_count() )