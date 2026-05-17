print("Задача 4")
correct_password = "secret123"
user_input_password = input("Введите пароль: ")
if user_input_password == correct_password:
    print("Доступ разрешен. ")
else:
    print("Неверный пароль. ")