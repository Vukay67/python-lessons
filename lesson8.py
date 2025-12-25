# .find(подстрока) - ищет подстроку в строке. Если нашел, то возвращает
#                    индекс, иначе -1

#       0123456                   27
str1 = "apple is my favorite fruit is"

# Покажет индекс первого "is"
print( str1.find("is") )
print( str1.find("orange") )

# Покажет индекс последнего "is"
print( str1.rfind("is") )
print( str1.rfind("orange") )

# Пример
# sentence = input("Введите текст: ")
# search = input("Введите что вы ищете: ")
# search_result = sentence.find(search)

# if search_result == -1: 
#     print("В строке нет того, что вы ищете") 
# else:
#     print(f"То, что вы ищете находится на индексе {search_result}")


# .index(подстрока) - то же самое, что и find, но если не найдено, то 
#                     возвращает ошибку ValueError
#       0123456789
str2 = "Apple is the fruit"

print( str2.index("e") )
print( str2.rindex("e") )

# print( str2.index("orange") ) - Ошибка ValueError


# .isdigit() - возвращает True, если строка состоит ТОЛЬКО из чисел, иначе False
str3 = "Adilet123"
str4 = "12345"

print( str3.isdigit() )
print( str4.isdigit() )

# .isalpha() - возвращает True, если строка состоит ТОЛЬКО из букв, иначе False
str5 = "adilet"

print( str5.isalpha() )

# .isalnum() - возвращает True, если строка состоит из чисел или букв, иначе False
str6 = "adilet123"

print( str6.isalnum() )

# .islower() - возвращает True, если строка состоит только из маленьких букв
str7 = "ADILET"
print( str7.islower() )

# .isupper() - возвращает True, если строка состоит только из больших букв
str8 = "ADILET"
print( str8.isupper() )

# .isspace() - возвращает True, если строка состоит из неотображаемых символов
str9 = "  \n \r"
print( str9.isspace() )

# .istitle() - возвращает True, если слова в строке начинаются с большой буквы
str10 = "Adilet Kasymbaev"
str11 = "my name is Anton"
print( str10.istitle() )
print( str11.istitle() )

# .startswith(подстрока) - возвращает True, если строка начинается подстрокой
# .endswith(подстрока) - возвращает True, если строка заканчивается подстрокой
str12 = "Orange"

print( str12.startswith("O") )
print( str12.endswith("ge") )

# ord(символ) - возвращает ASCII код символа
print( ord("0") )

# chr(код) - возвращает символ по ASCII коду
print( chr(32314) ) # 縺 - UTF-16

