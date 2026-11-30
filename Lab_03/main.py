for i in range(3):
    print("Добро пожаловать!")

x = 3
print("Номер в списке:", x)
print("Удвоенный номер:", x * 2)

a = float(input("Первое число: "))
b = float(input("Второе число: "))
c = float(input("Третье число: "))
print("Сумма первых двух:", a + b)
print("Максимум трёх:", max(a, b, c))

n = int(input("Целое число n: "))
if n >= 0:
    factorial = 1
    total = 0
    for i in range(1, n + 1):
        factorial *= i
        total += i
    print("Факториал:", factorial)
    print("Сумма от 1 до n:", total)
else:
    print("Число n должно быть неотрицательным.")

x = float(input("Основание степени: "))
y = float(input("Показатель степени: "))
if x >= 0:
    print("Квадратный корень:", x ** 0.5)
else:
    print("Действительного квадратного корня нет.")
if x == 0 and y < 0:
    print("Ноль нельзя возвести в отрицательную степень.")
else:
    print("Степень:", x ** y)
print("Число Пи примерно равно", 3.14159)
