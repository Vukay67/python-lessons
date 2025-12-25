store = {"хлеб", "молоко", "яйца", "сыр", "яблоко"}
shopping_list = {"молоко", "яблоко", "банан"}

# Что есть в магазине
available = shopping_list.intersection(store)
print("Есть в наличии:", available) # {'молоко', 'яблоко'}

# Чего нет в магазине
missing = shopping_list.difference(store)
print("Нет в наличии:" ,missing) # {'банан'}

# Точно ли все что мы хотим купить есть в магазине
is_all_available = shopping_list.issubset(store)
print(is_all_available)