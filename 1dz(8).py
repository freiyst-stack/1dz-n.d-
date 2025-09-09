def calculator():
    try:
        a = float(input("Введіть перше число (a): "))
        b = float(input("Введіть друге число (b): "))
        
        operation = input("Введіть операцію (+, -, *, /): ").strip()
        
        if operation == '+':
            result = a + b
            print(f"Результат: {a} + {b} = {result}")
        elif operation == '-':
            result = a - b
            print(f"Результат: {a} - {b} = {result}")
        elif operation == '*':
            result = a * b
            print(f"Результат: {a} * {b} = {result}")
        elif operation == '/':
            if b == 0:
                print("Ділення на нуль")
            else:
                result = a / b
                print(f"Результат: {a} / {b} = {result}")
        else:
            print("Невірна операція! Будь ласка, виберіть +, -, * або /")
            
    except ValueError:
        print("Помилка: будь ласка, введіть коректні числа!")
calculator()
