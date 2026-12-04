import random
check = 0
while True:
    num1 = random.randint(1, 100)
    num2 = random.randint(1, 100)
    num3 = random.randint(1, 100)
    num4 = random.randint(1, 100)
    answer1 = num1 + num2
    answer2 = num1 + num2 - num3
    answer3 = num1 + num2 - num3 * num4
    print("=== МЕНЮ Тренажера ===")
    print("Правильних відповідей: ", check)
    print("1. Перший рівень складності")
    print("2. Другий рівень складності")
    print("3. Третій рівень складності")
    print("4. Вихід")
    choice = int(input("Оберіть складність:"))
    if choice == 1:
        user_try = 3
        print("Розв'яжи:", num1, "+", num2)
        user_answer = int(input("Відповідь: "))
        while user_try > 0 and user_answer != answer1:
            print("Неправильно! Спроб залишилося:", user_try)
            print(num1, "+", num2)
            user_answer = int(input("Спробуйте ще раз: "))
            user_try -= 1
        if user_answer == answer1:
            print("Правильно!")
            check += 1
        else:
            print("Спроби закінчилися!")
    elif choice == 2:
        user_try = 3
        print("Розв'яжи:", num1, "+", num2, "-", num3)
        user_answer = int(input("Відповідь: "))
        while user_try > 0 and user_answer != answer2:
            print("Неправильно! Спроб залишилося:", user_try)
            print("Розв'яжи:", num1, "+", num2, "-", num3)
            user_answer = int(input("Спробуйте ще раз: "))
            user_try -= 1
        if user_answer == answer2:
            print("Правильно!")
            check += 1
        else:
            print("Спроби закінчилися!")
    elif choice == 3:
        user_try = 3
        print("Розв'яжи:", num1, "+", num2, "-", num3, "*", num4)
        user_answer = int(input("Відповідь: "))
        while user_try > 0 and user_answer != answer3:
            print("Неправильно! Спроб залишилося:", user_try)
            print("Розв'яжи:", num1, "+", num2, "-", num3, "*", num4)
            user_answer = int(input("Спробуйте ще раз: "))
            user_try -= 1
        if user_answer == answer3:
            print("Правильно!")
            check += 1
        else:
            print("Спроби закінчилися!")
    elif choice == 4:
        break
    else:
        print("Неправильна команда!")