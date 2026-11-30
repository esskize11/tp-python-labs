"""Арифметика, циклы и уравнения."""

from math import isfinite, sqrt


while True:
    print("1 — линейное, 2 — квадратное, 3 — арифметика, 0 — выход")
    try:
        choice = input().strip()
        if choice == "0":
            break

        if choice == "3":
            a, b = map(float, input("Введите два числа: ").split())
            if not isfinite(a) or not isfinite(b):
                raise ValueError
            print(f"Сумма: {a + b:g}, произведение: {a * b:g}, "
                  f"максимум: {max(a, b):g}")

            number = int(input("Целое число: "))
            if number % 2 == 0:
                print("Чётное")
            else:
                print("Нечётное")

            n = int(input("Верхняя граница n: "))
            if n < 0:
                raise ValueError
            for i in range(1, n + 1):
                print(i, end=" ")
            print()

            total = 0
            i = 1
            while i <= n:
                total += i
                i += 1
            print("Сумма ряда:", total)

        elif choice in ("1", "2"):
            # В обоих случаях решаем уравнение a*x² + b*x + c = 0.
            if choice == "1":
                b, c = map(float, input("Коэффициенты a и b: ").split())
                a = 0
            else:
                a, b, c = map(float, input("Коэффициенты a, b, c: ").split())
            if not all(map(isfinite, (a, b, c))):
                raise ValueError

            if a == 0:
                if b != 0:
                    print(f"x = {-c / b + 0:g}")
                elif c == 0:
                    print("Любое действительное x")
                else:
                    print("Решений нет")
            else:
                d = b * b - 4 * a * c
                if not isfinite(d):
                    raise ValueError
                print(f"D = {d:g}")
                if d < 0:
                    print("Действительных корней нет")
                elif d == 0:
                    print(f"x = {-b / (2 * a) + 0:g}")
                else:
                    x1 = (-b - sqrt(d)) / (2 * a)
                    x2 = (-b + sqrt(d)) / (2 * a)
                    print(f"x1 = {min(x1, x2) + 0:g}")
                    print(f"x2 = {max(x1, x2) + 0:g}")
        else:
            print("Неизвестная команда")
    except ValueError:
        print("Проверьте количество, формат и диапазон чисел.")
    except EOFError:
        break
