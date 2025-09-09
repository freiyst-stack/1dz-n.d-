def print_even_numbers_reverse():
    try:
        n = int(input("Введіть число n: "))
        
        if n < 2:
            print("Немає парних чисел у діапазоні від 1 до", n)
            return
        
        print(f"Парні числа від 1 до {n} у зворотному порядку:")
        if n % 2 == 0:
            start = n
        else:
            start = n - 1
        for number in range(start, 1, -2):
            print(number, end=" ")
            
    except ValueError:
        print("Будь ласка, введіть ціле число!")
print_even_numbers_reverse()
