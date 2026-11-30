"""Практическая работа 1. Вычисление средних значений."""

from math import isfinite


def read_numbers(prompt: str, count: int) -> list[float]:
    while True:
        parts = input(prompt).split()
        if len(parts) != count:
            print(f"Введите ровно {count} чисел через пробел.")
            continue
        try:
            values = []
            for part in parts:
                value = float(part)
                if not isfinite(value):
                    raise ValueError
                values.append(value)
            return values
        except ValueError:
            print(f"Введите ровно {count} чисел через пробел.")


def main() -> None:
    print("Serghei Tolmaciov, TI-265")
    first, second = read_numbers("Два числа: ", 2)
    print(f"Среднее двух: {(first + second) / 2:.12g}")
    while True:
        try:
            count = int(input("Количество чисел: "))
            if count > 0:
                break
        except ValueError:
            pass
        print("Количество должно быть положительным целым.")
    values = read_numbers("Числа ряда: ", count)
    print(f"Среднее ряда: {sum(values) / count:.12g}")


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        raise SystemExit("Ввод завершён до получения всех данных.")
