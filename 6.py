try:
    data = input("Введіть числа через пробіл: ")

    items = data.split()
    numbers = []

    for item in items:
        try:
            num = float(item)
            numbers.append(num)
        except ValueError:
            print("Попередження: пропущено некоректне значення:", item)

    total = sum(numbers)
    average = total / len(numbers)

    print("Сума:", total)
    print("Середнє:", average)

except ZeroDivisionError:
    print("Помилка: немає правильних чисел")

finally:
    print("Завершення обробки даних")