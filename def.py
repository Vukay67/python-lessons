# Функция def - это конструкция, которая позволяет создать блок кода
# и переиспользовать его дальше в коде
# (def - define - обьявить)

# def название_функции(аргумент, ...):
#   ...код

# DRY - Don't Repeat Yourself - Не повторяй себя

def say_hello():
    print("Hello")

say_hello()
say_hello()

# Аргументы функции
def two_plus(a, b):
    print(a + b)

two_plus(5, 5) # a = 5, b = 5
two_plus(2, 9) # a = 2, b = 9
two_plus("adi", "let") # a = "adi", b = "let" 

def say_hello(name):
    print(f"Привет, {name}")

say_hello("Adilet") # name = "Adilet"


# Ключевое слово return - позволяет "вернуть" значение из функции
def multiply(a, b, c):
    return a * b * c

x = multiply(2, 5, 9)
print(x * 20)

def divide(a, b):
    # a = 5, b = 2
    if a == 0 or b == 0:
        return 0
    else:
        return a / b
    
y = divide(5, 2)
print(y)

# Стандартные значения у аргументов
def get_sum(a = 1, b = 1):
    return a + b

x = get_sum(5)
print(x)