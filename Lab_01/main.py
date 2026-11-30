print("Serghei Tolmaciov, TI-265")

a = float(input("Первое число: "))
b = float(input("Второе число: "))
print("Среднее двух:", (a + b) / 2)

n = int(input("Количество чисел: "))
if n > 0:
    total = 0
    for i in range(n):
        total += float(input("Число: "))
    print("Среднее ряда:", total / n)
else:
    print("Количество должно быть больше нуля.")
