"""Вычисления, броски кубика и дата."""

import math
import random
from datetime import datetime


for i in range(3):
    print("Добро пожаловать!")

number_in_group = 3
x = number_in_group
double_x = x * 2
print("x =", x)
print("Удвоенное x =", double_x)

while True:
    print("1 — факториал, 2 — максимум, 3 — кубик, 4 — дата и время,")
    print("5 — сумма двух, 6 — сумма ряда, 7 — корень, π и степень, 0 — выход")
    try:
        choice = input().strip()
        if choice == "0":
            break

        if choice in ("1", "3", "6"):
            n = int(input("Введите неотрицательное целое число: "))
            if n < 0:
                print("Нужно неотрицательное целое число.")
                continue

            if choice == "1":
                result = 1
                for i in range(1, n + 1):
                    result *= i
                print("Факториал:", result)
            elif choice == "3":
                print("Броски:", end="")
                for i in range(n):
                    print("", random.randint(1, 6), end="")
                print()
            else:
                total = 0
                for i in range(1, n + 1):
                    total += i
                print("Сумма ряда:", total)

        elif choice == "4":
            print("Сейчас:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

        elif choice in ("2", "5", "7"):
            parts = input("Введите числа через пробел: ").split()
            values = list(map(float, parts))
            if not all(map(math.isfinite, values)):
                raise ValueError("Введите конечные числа.")

            if choice == "2":
                a, b, c = values
                print("Максимум:", max(a, b, c))
            else:
                a, b = values
                if choice == "5":
                    print("Сумма:", a + b)
                else:
                    print("√x =", math.sqrt(a), "π =", math.pi,
                          "x^y =", math.pow(a, b))
        else:
            print("Неизвестная команда")
    except (ValueError, OverflowError):
        print("Ошибка: проверьте формат, количество и диапазон чисел.")
    except EOFError:
        break
