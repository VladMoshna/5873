# my_list = ["orange", "apple"]

# # print(my_list[10])

# # print(10 / 0)

# def recursion():
#     recursion()

# recursion()

operation = ["+", "-", "*", "/"]

while True:
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        action = input("Enter operation: ")
        if action not in operation:
            raise Exception(action)
        match action:
            case "+": print(f"{num1} + {num2} = {num1 + num2}")
            case "-": print(f"{num1} - {num2} - {num1 - num2}")
            case "*": print(f"{num1} * {num2} = {num1 * num2}")
            case "/": print(f"{num1} / {num2} = {num1 / num2}")
    except ZeroDivisionError:
        print("Cannot divide by zero")

    except ValueError:
        print("Incorrect number!")

    except Exception as ax:
        print(f"Incorrect operation {ax.args[0]}")

    finally:
        repeat = input("Continue(Y/N)?: ")
        if repeat == "N":
            break
