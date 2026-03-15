try:
    dollars = float(input("Введіть суму в доларах: "))
    rate = float(input("Введіть курс обміну: "))

    if rate == 0:
        raise Exception("Курс обміну не може дорівнювати нулю")

    euros = dollars * rate
    print("Сума в євро:", euros)

except ValueError:
    print("Помилка: потрібно вводити числа!")

except Exception as e:
    print("Помилка:", e)

finally:
    print("Операцію завершено.")