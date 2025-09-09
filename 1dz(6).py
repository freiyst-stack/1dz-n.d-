def factorial_iterative():
    try:
        n = int(input("Введіть число n: "))
        
        if n < 0:
            print("Факторіал визначений тільки для невід'ємних чисел!")
            return
        
        result = 1
        for i in range(1, n + 1):
            result *= i
        
        print(f"{n}! = {result}")
        
    except ValueError:
        print("Будь ласка, введіть ціле число!")
factorial_iterative()
