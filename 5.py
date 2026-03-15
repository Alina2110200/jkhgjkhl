try:
    order = input("Введіть номер замовлення: ")

    if not order.startswith("ORD") or not order[3:].isdigit():
        raise Exception("Неправильний формат номера замовлення")

    print("Номер замовлення правильний")

except Exception as e:
    print("Помилка:", e)

finally:
    print("Перевірку завершено")