# Декоратор в Python - это функция, которая принимает другую функцию как
# аргумент, модифицирует или как-то расширяет ее, а затем возвращает новую
# функцию.

# Декораторы часто применяются, чтобы не дублировать код. Применяется например
# для логирование, проверка прав, измерения времени выполнения.


# Как передать функцию в функцию?
def outer(foo):
    foo()
    print('Я выполнил функцию переданную в аргумент')

def inner():
    print("---Я фукнция inner и я выполняюсь---")

outer(inner)

# Шаблон декоратора:
# def название_декоратора(func):
#   def wrapper():
#       код до выполнения func
#       func()
#       код после выполнения func
#   return wrapper

import time

# time.time() - возвращает количество секунд прошедших с 1 января 1970 (Epoch)
# print( time.time() )

def gag_decorator(func):
    def wrapper():
        print("Привет")
        func()
        print("Пока")
    return wrapper

def speedtest_decorator(func):
    def wrapper():
        start = time.time()
        func()
        end = time.time()
        print(f"Функция выполнилась за: {end - start} сек.")
    return wrapper

# применение декоратора с помощью @название_декоратора
# декораторы можно наслаивать пирог

@speedtest_decorator
@gag_decorator
def show_pi():
    for i in range(1, 100000000):
        i * 100
    print("3.141592635...")

show_pi()

# Старый метод использования декоратора:
# decorated = gag_decorator(show_pi)
# decorated()