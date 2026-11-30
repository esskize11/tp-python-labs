"""Циклы, арифметика и решение уравнений над действительными числами."""

from math import isfinite, sqrt


def numbers(count: int) -> list[float]:
    parts = input("Коэффициенты / числа: ").split()
    if len(parts) != count:
        raise ValueError(f"Требуется чисел: {count}.")
    values = []
    for part in parts:
        value = float(part)
        if not isfinite(value):
            raise ValueError("Введите конечное число.")
        values.append(value)
    return values


def arithmetic() -> None:
    a, b = numbers(2)
    print(f"Сумма: {a + b:.12g}, произведение: {a * b:.12g}, "
          f"максимум: {max(a, b):.12g}")
    k = int(input("Целое число: "))
    print("Нечётное" if k % 2 else "Чётное")
    n = int(input("Верхняя граница n: "))
    if n < 0:
        raise ValueError("Введите n ≥ 0.")
    for i in range(1, n + 1):
        print(i, end=" ")
    print()
    total = 0
    i = 1
    while i <= n:
        total += i
        i += 1
    print("Сумма ряда:", total)


def linear(a: float, b: float) -> None:
    if a != 0:
        root = 0 if b == 0 else -b / a
        print(f"x = {root:.12g}")
    elif b == 0:
        print("Любое действительное x")
    else:
        print("Решений нет")


def quadratic(a: float, b: float, c: float) -> None:
    if a == 0:
        linear(b, c)
        return
    d = b * b - 4 * a * c
    if not isfinite(d):
        raise ValueError("Слишком большие коэффициенты.")
    print(f"D = {d:.12g}")
    if d < 0:
        print("Действительных корней нет")
    elif d == 0:
        root = 0 if b == 0 else -b / (2 * a)
        print(f"x = {root:.12g}")
    else:
        delta = sqrt(d)
        # Сначала вычисляем корень без вычитания близких чисел.
        if b >= 0:
            x1 = (-b - delta) / (2 * a)
        else:
            x1 = (-b + delta) / (2 * a)
        # По теореме Виета x1 · x2 = c / a.
        x2 = 0 if c == 0 else c / (a * x1)
        if x1 > x2:
            x1, x2 = x2, x1
        print(f"x1 = {x1:.12g}")
        print(f"x2 = {x2:.12g}")


def main() -> None:
    while True:
        print("1 — линейное, 2 — квадратное, 3 — арифметика, 0 — выход")
        choice = input().strip()
        try:
            if choice == "0":
                return
            elif choice == "1":
                a, b = numbers(2)
                linear(a, b)
            elif choice == "2":
                a, b, c = numbers(3)
                quadratic(a, b, c)
            elif choice == "3":
                arithmetic()
            else:
                print("Неизвестная команда")
        except (ValueError, OverflowError, ZeroDivisionError):
            print("Проверьте количество, формат и диапазон чисел.")


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        pass
