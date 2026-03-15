try:
    grades = input("Введіть оцінки через пробіл: ")
    
    grades_list = grades.split()
    numbers = []

    for g in grades_list:
        numbers.append(float(g))

    average = sum(numbers) / len(numbers)

    print("Середнє значення:", average)

except ValueError:
    print("Помилка: введено не число")

except ZeroDivisionError:
    print("Помилка: список порожній")

finally:
    print("Завершення обчислень")