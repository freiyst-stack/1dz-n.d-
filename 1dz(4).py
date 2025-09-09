def print_numbers():
    try:
        start = int(input("Введіть початкове число: "))
        end = int(input("Введіть кінцеве число: "))
        
        print(f"\nЧисла від {start} до {end}:")
        
        if start <= end:
            for number in range(start, end + 1):
                print(number, end=" ")
        else:
            for number in range(start, end - 1, -1):
                print(number, end=" ")
                
    except ValueError:
        print("Будь ласка, введіть цілі числа!")
print_numbers()
