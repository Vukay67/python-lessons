# set - Множество
# Это тип данных, который позволяет хранить список отсортированных и
# уникальных значений

# 1 способ: литеральный
nums = {4, 2, 1, 1, 2, 3, 4, 5, 6}
print(nums)

# 2 способ: функция set()
# set(последовательность) - превращает последовательность во множество
fruits = set(["Яблоко", "Апельсин", "Груша", "Апельсин"])
print(fruits)

# len() - считает и возвращает количество элементов в списке/символов в строке
# in
nums = {3, 2, 4, 1}

print( len(nums) )
print( 4 in nums )

# set.isdisjoint(other) - вернет True, если множество set и other не имеют 
# общих элементов. Иначе False
class1 = {'Adilet', 'Said', 'Atabek'}
class2 = {'Bayel', 'Akmat', 'Elmurat', 'Adilet'}

result = class1.isdisjoint(class2)
print(result) # False
print("=" * 30)

# set == other - проверяет принадлежат ли элементы set элементам other
nums1 = {1, 2, 3}
nums2 = {3, 1, 2} # {1, 2, 3}

print(nums1, nums2)
print(nums1 == nums2)
print("=" * 30)

# set.issubset(other) или set <= other - все элементы set принадлежат other
# set.issuperset(other) или set >= other - аналогично.
fruits1 = {"Груша", "Яблоко"}
fruits2 = {"Апельсин", "Груша", "Яблоко"}

result = fruits1.issubset(fruits2)
print(result)

result = fruits2.issuperset(fruits1)
print(result)

# set.union(other, ...) или set | other | ... - объединение нескольких множеств.
class1 = {'Umar', 'Imran', 'Ariet'}
class2 = {'Muhammad', 'Sultan', 'Talgarbek'}

# class_union = class1.union(class2)
class_union = class1 | class2
print(class_union)

# set.intersection(other, ...) или set & other & ... - пересечение.
fruits1 = {"Груша", "Яблоко", "Банан"}
fruits2 = {"Апельсин", "Яблоко", "Банан", "Ананас"}

result = fruits1.intersection(fruits2) # {'Банан', 'Яблоко'} - элементы пересечения
print(result)

# set.difference(other, ...) или set - other - ... - множество из всех элементов set, не принадлежащие ни одному из other.
fruits1 = {"Груша", "Яблоко", "Банан"}
fruits2 = {"Апельсин", "Яблоко", "Банан", "Ананас"}

result = fruits1.difference(fruits2)
print(result) # {'Груша'}

# set.symmetric_difference(other); set ^ other - множество из элементов, встречающихся в одном множестве, но не встречающиеся в обоих.
fruits1 = {"Груша", "Яблоко", "Банан"}
fruits2 = {"Апельсин", "Яблоко", "Банан", "Ананас"}

result = fruits1.symmetric_difference(fruits2)
print(result) # {'Апельсин', 'Ананас', 'Груша'}

# set.copy() - копия множества
a = {1, 2, 3}
b = a.copy()

a.add(4)
print(a, b)

# set.update(other, ...); set |= other | ... - объединение
a = {1, 2, 3}
b = {4, 5, 6}

a.update(b)
print(a, b)

# set.intersection_update(other, ...); set &= other & ... - пересечение
a = {"Апельсин", "Груша", "Яблоко"}
b = {"Апельсин", "Груша", "Ананас"}

a.intersection_update(b)
print(a)

# set.add(elem) - добавляет элемент в множество.
a = {1, 2}

a.add(3)
a.add(4)
print(a)

# set.remove(elem) - удаляет элемент из множества. KeyError, если такого элемента не существует.
b = {1, 2, 3}

b.remove(2)
# b.remove(5) - KeyError если не элемент не найден
print(b)

# set.discard(elem) - удаляет элемент, если он находится в множестве.
b = {1, 2, 3}

b.discard(2)
print(b)

# set.pop() - удаляет первый элемент из множества. Так как множества не упорядочены, нельзя точно сказать, какой элемент будет первым.
b = {1, 2, 3}

b.pop()
b.pop()
print(b)

# set.clear() - очистка множества.
b = {1, 2, 3}

b.clear()
print(b)


# frozenset(послседовательность) - превращает последовательность в frozenset
x = [1, 2, 3, 3, 4, 1, 1]
x_frozen = frozenset(x)

print(x_frozen)


# Размеры каждой последовательности

string = "1 2 3 4 5"
lst = [1, 2, 3, 4, 5]
tpl = (1, 2, 3, 4, 5)
st = {1, 2, 3, 4, 5}
fzst = frozenset({1, 2, 3, 4, 5})

print( string.__sizeof__() )
print( lst.__sizeof__() )
print( tpl.__sizeof__() )
print( st.__sizeof__() )
print( fzst.__sizeof__() )