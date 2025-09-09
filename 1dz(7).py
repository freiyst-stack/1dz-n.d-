def determine_grade():
    try:
        score = int(input("Введіть кількість балів (0-100): "))
        
        if score < 0 or score > 100:
            print("Помилка: бали повинні бути в діапазоні від 0 до 100!")
            return
        
        if score >= 90:
            grade = "відмінно"
        elif score >= 70:
            grade = "добре"
        elif score >= 50:
            grade = "задовільно"
        else:
            grade = "незадовільно"
        
        print(f"Оцінка: {grade} ({score} балів)")
        
    except ValueError:
        print("Будь ласка, введіть ціле число!")
determine_grade()
