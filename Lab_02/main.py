# Арифметика и циклы
a = float(input("Первое число: "))
b = float(input("Второе число: "))
print("Сумма:", a + b)
print("Произведение:", a * b)
print("Максимум:", max(a, b))

number = int(input("Целое число: "))
if number % 2 == 0:
    print("Чётное")
else:
    print("Нечётное")

n = int(input("Число n: "))
for i in range(1, n + 1):
    print(i)

total = 0
i = 1
while i <= n:
    total += i
    i += 1
print("Сумма ряда:", total)

# Линейное уравнение
print("Уравнение ax + b = 0")
a = float(input("a: "))
b = float(input("b: "))
if a != 0:
    print("x =", -b / a)
elif b == 0:
    print("Любое действительное x")
else:
    print("Решений нет")

# Квадратное уравнение
print("Уравнение ax² + bx + c = 0")
a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))

if a == 0:
    if b != 0:
        print("x =", -c / b)
    elif c == 0:
        print("Любое действительное x")
    else:
        print("Решений нет")
else:
    d = b * b - 4 * a * c
    print("D =", d)
    if d > 0:
        root = d ** 0.5
        print("x1 =", (-b - root) / (2 * a))
        print("x2 =", (-b + root) / (2 * a))
    elif d == 0:
        print("x =", -b / (2 * a))
    else:
        print("Действительных корней нет")
