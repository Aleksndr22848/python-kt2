print("Задача 2")
try:
    height = int(input("Введите ваш рост в сантиметрах: "))
    if height > 120:
        print("Добро пожаловать!")
    else:
        print("Извините, вы гном(. ")

except ValueError:
    print("Ошибка: Введите ваш рост как целое число.")
