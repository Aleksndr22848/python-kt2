print("Задача 3")
try:
    number = float(input("Введите любое число: "))
    if number > 0:
        print("Положительное.")
    elif number < 0:
        print("Отрицательное.")
    else: 
        print("Это ноль.")
except ValueError:
    print("Ошибка: Введите корректное число.")
