while True:
    try:
        A = int(input("Введите число:"))
        B = int(input("Введите число:"))
    except ValueError:
        print("Ошибка введите число")
        continue
    print("Выберите действие + - * /")
    C = input("Выберите оператор:")
    if C == '/' and B == 0:
        print("На 0 делить нельзя")
        continue
    if C == '+':
        S = A + B
    elif C == '*':
        S = A * B
    elif C == '/':
        S = A / B
    elif C == '-':
        S = A - B
    else:
        print("Неверный оператор!")
        continue
    print("Результат:",S)
    print("Нужны еще вычисления?")
    D = input("Ответ:")
    if D == 'Yes' or D == 'Y' or D == 'YES' or D == 'yes' or D == 'y':
        continue
    elif D == 'No' or D == 'N' or D == 'NO' or D == 'no' or D == 'n':
        break