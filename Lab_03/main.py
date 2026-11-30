"""Функции, область видимости, рекурсия и стандартные модули."""

import math
import random
from datetime import datetime

n = 3  # Номер студента в списке группы.
x = n


def приветствие() -> None:
    print("Добро пожаловать!")


def сумма(a: float, b: float) -> float:
    return a + b


def максимум(a: float, b: float, c: float) -> float:
    return max(a, b, c)


def локальная() -> int:
    x = n * 2
    print("Локальная x =", x)
    return x


def факториал(k: int) -> int:
    if k < 0:
        raise ValueError("Нужно неотрицательное целое число.")
    if k == 0:
        return 1
    return k * факториал(k - 1)


def сумма_ряда(k: int) -> int:
    if k < 0:
        raise ValueError("Нужно неотрицательное целое число.")
    if k == 0:
        return 0
    return k + сумма_ряда(k - 1)


def числа(count: int) -> list[float]:
    parts = input(f"Введите {count} числа: ").split()
    if len(parts) != count:
        raise ValueError("Проверьте количество и формат чисел.")
    values = []
    for part in parts:
        value = float(part)
        if not math.isfinite(value):
            raise ValueError("Введите конечное число.")
        values.append(value)
    return values


def main() -> None:
    for _ in range(3):
        приветствие()
    local_value = локальная()
    print(f"Вне функции: глобальная x = {x}, "
          f"возвращённая локальная = {local_value}")
    while True:
        print("1 — факториал, 2 — максимум, 3 — кубик, 4 — дата и время,")
        print("5 — сумма двух, 6 — сумма ряда, "
              "7 — корень, π и степень, 0 — выход")
        choice = input().strip()
        try:
            if choice == "0":
                return
            elif choice == "1":
                print("Факториал:", факториал(int(input("n: "))))
            elif choice == "2":
                a, b, c = числа(3)
                print("Максимум:", максимум(a, b, c))
            elif choice == "3":
                count = int(input("Число бросков: "))
                if count < 0:
                    raise ValueError("Число бросков должно быть ≥ 0.")
                rolls = []
                for _ in range(count):
                    rolls.append(str(random.randint(1, 6)))
                print("Броски:", " ".join(rolls))
            elif choice == "4":
                print("Сейчас:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
            elif choice == "5":
                a, b = числа(2)
                print("Сумма:", сумма(a, b))
            elif choice == "6":
                print("Сумма ряда:", сумма_ряда(int(input("n: "))))
            elif choice == "7":
                a, b = числа(2)
                print("√x =", math.sqrt(a), "π =", math.pi,
                      "x^y =", math.pow(a, b))
            else:
                print("Неизвестная команда")
        except RecursionError:
            print("Число слишком велико для рекурсивного вызова.")
        except (ValueError, OverflowError) as error:
            print("Ошибка:", error)


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        pass
