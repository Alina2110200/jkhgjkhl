balance = 1000

try:
    amount = int(input("Введіть суму для зняття: "))

    if amount % 10 != 0 or amount > balance:
        raise Exception("Некоректна сума для зняття")

    balance -= amount
    print("Гроші знято. Залишок:", balance)

except ValueError:
    print("Помилка: потрібно вводити число")

except Exception as e:
    print("Помилка:", e)

finally:
    print("Транзакцію завершено")