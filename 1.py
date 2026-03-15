try:
    price = float(input("Введіть початкову ціну: "))
    discount = float(input("Введіть відсоток знижки: "))

    final_price = price - (price * discount / 100)

    print("Фінальна ціна:", final_price)

except ValueError:
    print("Помилка: потрібно вводити числа!")