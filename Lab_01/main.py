"""Среднее арифметическое двух чисел и ряда."""

from math import isfinite


print("Serghei Tolmaciov, TI-265")

try:
    while True:
        try:
            a, b = map(float, input("Два числа: ").split())
            if isfinite(a) and isfinite(b):
                break
        except ValueError:
            pass
        print("Введите ровно 2 числа через пробел.")

    print(f"Среднее двух: {a / 2 + b / 2:.12g}")

    while True:
        try:
            n = int(input("Количество чисел: "))
            if n > 0:
                break
        except ValueError:
            pass
        print("Количество должно быть положительным целым.")

    while True:
        try:
            numbers = list(map(float, input("Числа ряда: ").split()))
            if len(numbers) == n and all(map(isfinite, numbers)):
                break
        except ValueError:
            pass
        print(f"Введите ровно {n} чисел через пробел.")

    print(f"Среднее ряда: {sum(numbers) / n:.12g}")
except EOFError:
    raise SystemExit("Ввод завершён до получения всех данных.")
