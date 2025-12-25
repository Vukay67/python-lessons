class QuizVariantError(Exception):
    pass

print("==== ДОБРО ПОЖАЛОВАТЬ В ВИКТОРИНУ! ====")
print("")

solved = 0

print("1. Какой город является столицей Германии?")
print("   а) Кёльн б) Берлин в) Мюнхен г) Штутгард")
first_q = input("Ввод (один из вариантов): ")
if first_q == "а" or first_q == "б" or first_q == "в" or first_q == "г":
    if first_q == "б":
        solved += 1
        print("Правильный вариант. Следующий вопрос")
    else:
        print("Неправильный вариант. Следующий вопрос.")
else:
    raise QuizVariantError("Вы ввели неправильное значение!")

print("2. Что означает ДНК?")
print("   а) Крутой б) Дебил в) Дезоксирибонуклеиновая кислота г) ДаНаКА")
second_q = input("Ввод (один из вариантов): ")
if second_q == "а" or second_q == "б" or second_q == "в" or second_q == "г":
    if second_q == "в":
        solved += 1
        print("Правильный вариант. Следующий вопрос")
    else:
        print("Неправильный вариант. Следующий вопрос.")
else:
    raise QuizVariantError("Вы ввели неправильное значение!")

print("3. Какая самая редкая группа крови?")
print("   а) АБ отрицательный б) АДилет в) АГ положительный г) АЮ прекрасный")
third_q = input("Ввод (один из вариантов): ")
if third_q == "а" or third_q == "б" or third_q == "в" or third_q == "г":
    if third_q == "а":
        solved += 1
        print("Правильный вариант. Следующий вопрос")
    else:
        print("Неправильный вариант. Следующий вопрос.")
else:
    raise QuizVariantError("Вы ввели неправильное значение!")

print("=" * 80)
print("")
print(f"Поздравляю с окончанием викторины! Ваш результат {solved}/3")