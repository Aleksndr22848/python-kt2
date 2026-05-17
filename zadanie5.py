print("Задача 5")
try:
    purchase_amount = float(input("Введите сумму покупки в рублях: "))
    if purchase_amount > 1000:
        discount_percentage = 0.10 #
        discount_amount = purchase_amount * discount_percentage
        final_amount = purchase_amount - discount_amount
        print(f"Сумма покупки: {purchase_amount:.2f} руб.")
        print(f"Применена скидка 10% ({discount_amount:.2f} руб.).")
        print(f"Итоговая сумма со скидкой: {final_amount:.2f} руб. ")
    else:
        print(f"Сумма покупки: {purchase_amount:.2f} руб.")
        print("Скидка не применяется.")
        print(f"Итоговая сумма: {purchase_amount:.2f} руб. ")
except ValueError:
    print("Ошибка: Введите корректную сумму покупки (число).")
