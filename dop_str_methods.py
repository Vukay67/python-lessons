# .upper() - сделает строку большой
fruit = "apple"
print( fruit.upper() )

# .lower() - сделает строку маленькой
fruit = "APPLE"
print( fruit.lower() )

# .capitalize() - сделает первую букву строки большой
# .title() - первую букву каждого слова в строке делает большой
fruit = "orange meets apple"
print( fruit.capitalize() )
print( fruit.title() )

# .replace(старое значение, новое значение) - заменит старое значение в строке на
# новое
fruit = "orange meets apple"
print( fruit.replace("apple", "watermelon") )
print( fruit.replace(" ", "-") )
print( fruit.replace("apple", "melon").upper() )

# ...

x = input("Введите слово: ").lower() # x = "ANANA"
first_l = x[0] # "A"
last_l = x[-1] # "A"

if first_l == "a" and last_l == "a":
    print("Эта строка начинается на А и заканчивается на А")
else:
    print("Обычная строка")