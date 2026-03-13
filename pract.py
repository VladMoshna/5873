# zavd 1
try:
    price = float(input("Введіть початкову ціну: "))
    discount = int(input("Введіть знижку у відсотках: "))
    result = price - ((price / 100) * discount)
    if discount > 100:
        raise Exception
    print(f"Ціна зі знижкою: {result} грн")

except ValueError:
    print("Неккоректна ціна/знижка!")
except Exception:
    print("Знижки більше 100% бути не може!")

# zavd 2
try:
    dollars = float(input("Введіть суму у долларах: "))
    exchange = float(input("Введіть курс євро: "))
    if exchange == 0:
        raise Exception("Курс обміну не може дорівнювати нулю")
    euros = dollars / exchange
    
except ValueError:
    print("Некоректна кількість долларів!")
except Exception as e:
    print("Курс дол/євр не може дорівнювати 0!")
finally:
    print("Операція закінчилась.")
    print(f"{dollars} долларів за курсом {exchange} дол/євр: {euros} євро")

# zavd 3
try:
    grades_input = input("Введіть оцінки студентів через пробіл: ")
    grades = [int(x) for x in grades_input.split()]
    average = sum(grades) / len(grades)
    print("Середнє значення оцінок:", average)

except ValueError:
    print("Введено некоректне значення.")

except ZeroDivisionError:
    print("Список оцінок порожній.")

finally:
    print("Завершення обчислень")

# zavd 4
try:
    balance = 1500
    withdraw_money = int(input("Введіть скільки грошей зняти з картки: "))
    if withdraw_money > balance:
        raise Exception("Некоректна сума для зняття")
    
except ValueError:
    print("Введено некоректне значення!")
except Exception as e:
    print(e)
finally:
    print(f"Транзакція на суму {withdraw_money} виконана.")

# zavd 5
try:
    order_number = input("Введіть номер замовлення: ")

    
    if len(order_number) < 4 or order_number[:3] != "ORD" or not order_number[3:].isdigit():
        raise Exception("Неправильний формат номера замовлення")

    print("Номер замовлення прийнято:", order_number)

except Exception as e:
    print(e)

finally:
    print("Перевірку номера замовлення завершено.")

# zavd 6

try:
    numbers_str = input("Введіть послідовність чисел через пробіл: ")
    numbers_list = numbers_str.split()

    valid_numbers = []

    for item in numbers_list:
        try:
            num = float(item)
            valid_numbers.append(num)
        except ValueError:
            print(f"Попередження: '{item}' не є числом і буде пропущено.")

    try:
        total = sum(valid_numbers)
        average = total / len(valid_numbers)
        print("Сума:", total)
        print("Середнє значення:", average)
    except ZeroDivisionError:
        print("Список чисел порожній, неможливо обчислити середнє.")

except Exception as e:
    print(e)

finally:
    print("Обробку даних завершено.")
