# Типы данных:
"Adilet" # str
2.2 # float
1, 2, 3 # int
True, False # bool

# Операторы сравнения
# > < == != >= <=
print(5 > 2)
print(6 < 2)
print(8 == 8)
print(5 != "salam")

print(5 >= 5)
print(5 >= 2)

# Логические операторы
# and or not

# Если слева и справа от него True, он сам вернет True. Иначе False
#     False      False
print(5 > 8 and 8 < 3)

# Если хотя бы с одной стороны True, он сам вернет True. Иначе False
#     True     False
print(5 > 2 or 9 < 2)

# not превращает True в False и наоборот
print(not True)
print(not False)

age = 12
print(not age <= 18) # False


# if-конструкция - позволяет выполнять код по условию
# if условие:
#   код
# (Если условие вернуло True - код выполнится, иначе не выполнится)

age = 22

if age <= 18:
    print("Вы несовершеннолетний")

# if условие:
#   код (Выполнится если условие вернуло True)
# elif условие:
#   код (Выполнится если верхний if вернул False)
# elif условие:
#   код (Выполнится если верхний if вернул False)
# else:
#   код (Выполнится если условие вернуло False)

x = -5

if x == 0:
    print("Это ноль")
elif x == -5:
    print("-5 это магическое число")
else:
    print("Это другое число")