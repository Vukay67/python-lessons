# Циклы в Python

# print(1)
# print(2)
# print(3)
# print(4)
# print(5)
# print(6)
# print(7)
# print(8)
# print(9)
# print(10)

# for i in range(1, 1001):
#     print(i)


# Схема:
# range(от, до, шаг) - функция, которая позволяет создать числовой диапазон
# for название_переменной in range(от, до):
#   ...код...

#            5, 6, 7
# i = 5
# i = 6
# i = 7
for i in range(5, 8):
    print(i)

print("=" * 30)

for i in range(1, 21):
    if i % 3 == 0:
        print(i)

print("=" * 30)

veggie = "cucumber"

for i in veggie:
    print(i)

print("=" * 30)

sentence = "Его зовут Адилет. Адилет часто любит рыбачить. Адилет давно не был на рыбалке."
a_count = 0

for i in sentence.lower():
    if i == "а":
        a_count += 1

print(f"Здесь {a_count} букв А")

print("=" * 30)

# итерация - повторение кода в цикле
# break(ломать) - останавливает цикл
# continue(продолжить) - пропускает итерацию

for i in range(1, 11):
    if i != 8:
        print(i)
    else:
        break

print("=" * 30)

for i in range(1, 11):
    if i != 8:
        print(i)
    else:
        continue