# # Словарь - это тип данных, который позволяет хранить данные в парах 
# # ключ:значение.

# # Числа(1, ...)
# # Флоат(1.0, 2.0, ...)
# # Строки("любой текст")
# # Булеан(True, False)

# mitsubishi_lancer = {
#     'company': 'Mitsubishi',
#     'model': 'Lancer',
#     'color': 'red',
# }

# dodge_challenger = {
#     'company': 'Dodge',
#     'model': 'Challenger',
#     'color': 'black',
#     'is_in_garage': True,
#     'documents': ['Technical Passport', 'ID Card'],
#     'engine_volume': 5.5,
#     'price': 11000,
#     'price_currency': 'USD'
# }

# for key, value in dodge_challenger.items():
#     print(key + ":", value)


# Введите сколько предметов хотите положить: 3
# ====
# Введите название предмета: штаны
# Введите количество: 2
# ====
# Введите название предмета: футболка
# Введите количество: 5
# ====
# Введите название предмета: часы
# Введите количество: 1
# ====
# Ваш рюкзак состоит из:
# штаны(2)
# футболка(5)
# часы(1)

items_count = int(input('Введите сколько предметов хотите положить: '))
items = {}

for i in range(items_count):
    item_name = input('Введите название предмета: ')
    item_quantity = int(input('Введите количество: '))

    if item_name in items:
        items[item_name] += item_quantity
    else:
        items[item_name] = item_quantity
    print("=" * 4)

for key, value in items.items():
    print(f"{key}({value})")