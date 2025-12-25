# # Тип данных list(список)
# # Используется для хранения неупорядоченного списка данных любого типа

# # Схема: [элемент1, элемент2, ...]
# # Элементом может быть строка, число, булеан, float или другой list
# # У списков есть индексы, они работают точно также как у строк

# #            0          1          2
# fruits = ["Яблоко", "Апельсин", "Банан"]

# print(fruits)
# print(fruits[2])

# print("=" * 30)

# for i in fruits:
#     print(i)

# print("=" * 30)

# print(fruits[1:3])
# print(fruits[::-1])

# print("=" * 30)

# # Примеры:

# nums = [1, 2, 3, 4, 5]
# summa = 0

# for i in nums:
#     summa += i

# print(summa)

# print("=" * 30)

# #                  0                     1                 2
# #              0       1           0         1           0      1
# animals = [ ["Вид", "Птица"], ["Название", "Сова"], ["Возраст", 5] ]

# print(animals[0][1])

# print("=" * 30)

# # Методы списков

# # .append(данное) - добавит данное в конец списка
# fruits = ["Апельсин", "Яблоко"]
# print(fruits)

# fruits.append("Банан")
# print(fruits)

# print("=" * 30)

# # .extend(список) - расширяет один список другим
# products = ["Мука", "Яйца"]
# fruits = ["Апельсин", "Яблоко", "Банан"]

# products.extend(fruits)
# print(products)

# print("=" * 30)

# # .insert(индекс, данное) - вставит данное по указанному индексу в список
# #             0          1
# veggies = ["Огурец", "Помидор"]
# print(veggies)

# veggies.insert(1, "Морковка")
# print(veggies)

# print("=" * 30)

# # .remove(данное) - удаляет данное из списка
# fruits = ["Киви", "Гранат", "Ананас"]
# print(fruits)

# fruits.remove("Гранат")
# print(fruits)

# print("=" * 30)

# # .pop(индекс) - удалит элемент по индексу из списка и вернет. Если индекс
# #                не указан, то удалит последний элемент и вернет
# #            0        1         2
# fruits = ["Киви", "Гранат", "Ананас"]
# print(fruits)

# deleted = fruits.pop(1)

# print(fruits, deleted)
# print("=" * 30)

# # .index(данное, старт, конец) - возвращает индекс первого найденного элемента
# #                                в диапазоне со старта до конца
# #       0  1  2  3
# nums = [1, 2, 3, 4, 5, 6, 8, 9, 10]

# print( nums.index(4, 0, 4) )
# print("=" * 30)

# # .count(данное) - считает количество повторений данного в списке
# bools = [True, False, False, True, True, True, False, True]

# print( bools.count(True) )
# print( bools.count(False) )
# print("=" * 30)

# # .sort() - сортирует. Если список состоит из чисел, сортирует в порядке
# #           возрастания. Если список состоит из строк то в лексикографическом
# #           порядке. Если из булеанов, то превращает все True в 1, а все False
# #           в 0 и так сортирует.
# nums = [3, 5, 1, 2, 0, 9, 7]
# fruits = ["Апельсин", "Яблоко", "Банан"]

# nums.sort()
# print(nums)

# fruits.sort()
# print(fruits)

# # .reverse() - переворачивает список
# fruits = ["Апельсин", "Яблоко", "Банан"]

# fruits.reverse()
# print(fruits)

# # .copy() - копирует список
# a = [1, 2, 3]
# # b = a
# b = a.copy()

# a.append(4)

# print(a, b)

# # .clear() - очищает список
# x = [1, 2, 3]

# print(x)
# x.clear()
# print(x)

# # list(последовательность) - превращает любую последовательность в список

# # "apple"
# # range(1, 6)

# x = list("apple")
# y = list(range(1, 6))

# print(x)
# print(y)

# # len(список/строка) - считает количество символов в строке или кол-во элементов
# #                      в списке

# x = ["Adilet", "Atabek", "Akmat"]

# print( len(x) )

# # Новый тип данных:
# # Кортеж (tuple)

# # По сути кортеж это просто неизменяемый список(то есть у него нет append,
# # remove и т.д.)

# # (элемент1, элемент2, ...)

# week = ("Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье")

# print( week[6] )
# print( week[1:3] )
# print( week.index("Среда") )
# print( week.count("Среда") )

# # Что весит больше: список или кортеж?

# x = ["Адилет", "Акмат", "Атабек", "Байэл", "Элмурат"]
# y = ("Адилет", "Акмат", "Атабек", "Байэл", "Элмурат")

# print( x.__sizeof__() )
# print( y.__sizeof__() )

# # Функция tuple(последовательность) - превращает любую последовательность в кортеж
# x = [1, 2, 3]
# y = "apple"
# z = range(1, 6)

# print( tuple(x) ) # (1, 2, 3)
# print( tuple(y) ) # ("a", "p", "p", "l", "e")
# print( tuple(z) ) # (1, 2, 3, 4, 5)

# Журнал оценок

# Математика, Русский язык, Физика, Кыргызский язык

# 1. добавить оценку за предмет
# 2. посчитать среднюю оценку по предмету
# 3. посчитать среднюю оценку по всем предметам

# 1. добавить оценку за предмет
# человек пишет оценку
# человек выбирает предмет

# 2. посчитать среднюю оценку по предмету
# человек пишет название предмета
# программа считает и выводит среднюю оценку

# 4, 5, 5, 4, 3 - 5 уроков
# 4 + 5 + 5 + 4 + 3 = 21
# 21 / 5 = 4.2

# 3. посчитать среднюю оценку по всем предметам
# программа считает и выводит среднюю оценку по всем предметам

# 5 уроков
# Математика: 4, 4, 3, 3, 3  - 3.4
# Русский: 5, 5, 2, 3, 4     - 3.8
# Кыргызский: 2, 2, 3, 5, 5  - 3.4
# Физике: 5, 5, 5, 5, 4      - 4.8
# 4 предмета

# 3.4 + 3.8 + 3.4 + 4.8 = 15.4
# 15.4 / 4 = 3.85

class JournalError(Exception):
    pass

subject_mathematics = []
subject_russian = []
subject_kyrgyz = []
subject_physics = []
subjects = ("математика", "русский", "кыргызский", "физика")

while True:
    try:
        x = int(input("""Выберите действие:
1. Добавить оценку за предмет
2. Узнать средний балл за предмет
3. Узнать средний балл за все предметы
4. Увидеть оценки
>> """))
        
        if x == 1:
            grade = int(input("Введите оценку: "))

            if grade >= 2 and grade <= 5:
                subject = input("Введите предмет(математика, физика, кыргызский, русский): ")

                if subject in subjects:
                    if subject == "математика":
                        subject_mathematics.append(grade)
                    elif subject == "кыргызский":
                        subject_kyrgyz.append(grade)
                    elif subject == "русский":
                        subject_russian.append(grade)
                    elif subject == "физика":
                        subject_physics.append(grade)
                else:
                    raise JournalError("Ошибка! Выбран неправильный предмет")
            else:
                raise JournalError("Ошибка! Оценка должна быть от 2 до 5")
        elif x == 2:
            subject = input("Введите предмет(математика, физика, кыргызский, русский): ")

            if subject in subjects:
                if subject == "математика":
                    grades_len = len(subject_mathematics)
                    grades_sum = sum(subject_mathematics)

                    print(f"Ваша средняя оценка по предмету математика: {grades_sum / grades_len}")
                elif subject == "кыргызский":
                    grades_len = len(subject_kyrgyz)
                    grades_sum = sum(subject_kyrgyz)

                    print(f"Ваша средняя оценка по предмету кыргызский язык: {grades_sum / grades_len}")
                elif subject == "русский":
                    grades_len = len(subject_russian)
                    grades_sum = sum(subject_russian)

                    print(f"Ваша средняя оценка по предмету русский язык: {grades_sum / grades_len}")
                elif subject == "физика":
                    grades_len = len(subject_physics)
                    grades_sum = sum(subject_physics)

                    print(f"Ваша средняя оценка по предмету физика: {grades_sum / grades_len}")
            else:
                raise JournalError("Ошибка! Выбран неправильный предмет")
        elif x == 3:
            median_mathematics = sum(subject_mathematics) / len(subject_mathematics)
            median_russian = sum(subject_russian) / len(subject_russian)
            median_kyrgyz = sum(subject_kyrgyz) / len(subject_kyrgyz)
            median_physics = sum(subject_physics) / len(subject_physics)
            median_subjects = median_mathematics + median_russian + median_kyrgyz + median_physics

            print(f"Средняя оценка по всем предметам: {median_subjects / 4}")
        elif x == 4:
            print(f"Математика: {subject_mathematics}")
            print(f"Русский язык: {subject_russian}")
            print(f"Кыргызский язык: {subject_kyrgyz}")
            print(f"Физика: {subject_physics}")
        else:
            raise JournalError("Ошибка! Неправильное действие")
    except JournalError as e:
        print(e)
    except ValueError:
        print("Ошибка! Введите корректное значение")