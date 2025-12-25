# dict(dictionary) - словарь
# dict - это тип данных который позволяет хранить данные в виде пар ключ:значение

# переменная = {
#   "ключ": значение,
#   "ключ": значение,
# }

# 1. Литеральный способ создания
person = {
    "name": "Adilet",
    "age": 19,
    "workplace": "IT Run Academy" 
}

print( person["name"] )
print( person["age"] )
print( person["workplace"] )

# 2. С помощью функции dict()
# переменная = dict(ключ=значение, ...)
car = dict(company="Toyota", model="Camry 50", year=2012, color="black")
print(car)

# Как добавить ключ:значение в словарь?
# словарь["новый ключ"] = значение
person["height"] = 188
print(person)

# Как изменить значение существующего ключа?
# словарь["старый ключ"] = новое значение
person["age"] = 30
print(person)

# Как удалить ключ со значением?
# del словарь["ключ"]
del person["workplace"]
print(person)

# словарь.keys() - возвращает СПИСОК с ключами словаря
# словарь.values() - возвращает СПИСОК со значениями словаря
# словарь.items() - возвращает СПИСОК в котором каждый элемент это КОРТЕЖ
# из двух значений: ключ и значение
book = {
    'name': 'Бесцветный Цукуру Тадзаки',
    'author': 'Харуки Мураками',
    'page_count': 322,
    'release_date': '15.02.1990'
}

print("=" * 30)
print( book )
print( book.keys() )
print( book.values() )
print( book.items() )
print("=" * 30)

for i in book:
    print(i)
print("=" * 30)

for i in book.values():
    print(i)
print("=" * 30)

for key, value in book.items():
    print(key, value)
print("=" * 30)

# Методы словарей

movie = {
    'name': 'Форсаж 3: Токийский дрифт',
    'release_date': '12.02.2005',
    'gross': 159800000
}

# dict.setdefault(key[, default]) - возвращает значение ключа, но если его нет,
# не бросает исключение, а создает ключ со значением default (по умолчанию None).
# movie.setdefault('hello', 'салам)')
# movie.setdefault('name', 'NAME')

# словарь.get(ключ) - возвращает значение ключа, но если его нет, не 
# бросает исключение, а возвращает default (по умолчанию None).

# print( movie['hello'] ) - KeyError
print( movie.get('name') )

# словарь.update(другой_словарь) - обновляет словарь, добавляя пары 
# (ключ, значение) из other. Существующие ключи перезаписываются. 
# Возвращает None (не новый словарь!).

credits = {
    'director': 'Justin Leen',
    'main_actor': 'Adilet Kasymbaev',
    'name': 'Форсаж 3',
}

movie.update(credits)
print(movie)

# .pop и .popitem
deleted1 = movie.pop('gross')
print(deleted1)
print(movie)

deleted2 = movie.popitem()
print(deleted2)
print(movie)