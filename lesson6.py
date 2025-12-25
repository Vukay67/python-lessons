# Логические операторы
# and (и), or (или), not (не)


# условие and условие
# and вернет True, если условие слева и справа вернут True. Иначе False

#     True      True
print(5 > 2 and 5 < 10) # True

#     True      False
print(5 > 2 and 5 < 1) # False


# условие or условие
# or вернет True, если хотя бы одно из условие вернуло True. Иначе False

#     True      False
print(5 == 5 or 10 < 1) # True

#     False      False
print(5 == 10 or 10 < 1) # False


# not условие
# not превращает True в False и наоборот

print(not True)  # False
print(not False) # True

age = 12
#         12 > 18? False
print(not age > 18) # True