print("Задача 1")
try:
    number = int(input("Введите целое число: "))
    if number % 2 == 0:
        print("Число чётное.")
    else:
        print("Число нечётное.")
except ValueError:
    print("Ошибка: Введите целое число.")
