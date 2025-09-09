import random

def guess_number_game():
    secret_number = random.randint(1, 10)
    attempts = 3
    
    print("Вітаю в грі 'Вгадай число'!")
    print("Я загадав число від 1 до 10. У тебе 3 спроби!")
    
    for attempt in range(1, attempts + 1):
        print(f"\nСпроба {attempt} з {attempts}")
        try:
            guess = int(input("Введи свою догадку: "))
            
            if guess == secret_number:
                print(f"Вітаю! Ти вгадав число {secret_number}!")
                return
            elif guess < secret_number:
                print("Більше!")
            else:
                print("Менше!")
                
        except ValueError:
            print("Будь ласка, введи ціле число!")  
    print(f"\nНа жаль, ти не вгадав. Загадане число було: {secret_number}")
guess_number_game()
