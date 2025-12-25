# Цикл while
# (Повторять действие, пока...)

# while условие:
#   код

# count = 1

# while count <= 10:
#     print(count)
#     count += 1

# print("=" * 30)

# count = 10

# while count > 0:
#     print(count)
#     count -= 1

# Примеры

# while True:
#     x = int(input("Введите число: "))

#     if x == 7:
#         print("Вы угадали число!")
#         break
#     else:
#         print("Неправильно. Попробуйте еще раз.")

# true_login = "adikokey"
# true_password = "adikokey2005"
# attempt = 3

# while attempt > -1:
#     login = input("Введите логин: ")
#     password = input("Введите пароль: ")

#     if login == true_login and password == true_password:
#         print("Вы успешно вошли в систему!")
#         break
#     else:
#         print("Вы ввели неправильные данные. Попробуйте еще раз")
#         print(f"У вас осталось {attempt} попыток")
#         attempt -= 1

# Программа "Банкомат"

class AmountError(Exception):
    pass

balance = 300

while True:
    try:
        x = int(input("""Выберите действие:
    1. Пополнить баланс
    2. Вывести деньги
    3. Посмотреть баланс
    4. Закрыть программу
    """))
        
        if x == 1:
            amount = int(input("Введите сумму для пополнения: "))

            if amount > 0 and amount < 200000:
                print(f"Баланс успешно пополнен на сумму {amount} SOM")
                balance += amount
            else:
                raise AmountError("Ваш лимит 200000 SOM. Попробуйте еще раз")
        elif x == 2:
            amount = int(input("Введите сумму для вывода: "))

            if amount > 0 and amount < 200000:
                if balance - amount < 0:
                    raise AmountError(f"У вас недостаточно средств. Баланс {balance} SOM")
                else:
                    print(f"Вы успешно вывели {amount} SOM")
                    balance -= amount
            else:
                raise AmountError("Ваш лимит 200000 SOM. Попробуйте еще раз")
        elif x == 3:
            print(f"Ваш баланс {balance} SOM")
        elif x == 4:
            print("Завершение работы...")
            break
        else:
            raise ValueError("")
    except ValueError:
        print("Вы ввели некорректное значение. Попробуйте еще раз")
    except AmountError as e:
        print(e)