import datetime
def data():
    try:
        dataproverka = int(input("введите определенное количество дней : "))
    except ValueError:
        print("надо ввести число цифрами")
        return
    current_date = datetime.datetime.now()
    print("через", dataproverka, "дней будет", current_date + datetime.timedelta(days=dataproverka))
    print(dataproverka, "дней назад было", current_date - datetime.timedelta(days=dataproverka))

def calculate():
    try:
        matematika = int(input("выберите (деление = 1, умножение = 2, вычитание = 3, сложение = 4, возведение в степень = 5, извлечение корня = 6, квадратный корень = 7) : "))
    except ValueError:
        print("надо ввести число цифрами")
        return

    if matematika == 1:
        try:
            calculater = int(input("первое число : "))
            calculater_2 = int(input("второе число : "))
        except ValueError:
            print("надо ввести число цифрами")
            return
        if calculater_2 == 0:
            print("на ноль делить нельзя")
        else:
            print("решение", calculater, "/", calculater_2, "=", calculater / calculater_2)
    elif matematika == 2:
        try:
            calculater = int(input("первое число : "))
            calculater_2 = int(input("второе число : "))
        except ValueError:
            print("надо ввести число цифрами")
            return
        print("решение", calculater, "*", calculater_2, "=", calculater * calculater_2)
    elif matematika == 3:
        try:
            calculater = int(input("первое число : "))
            calculater_2 = int(input("второе число : "))
        except ValueError:
            print("надо ввести число цифрами")
            return
        print("решение", calculater, "-", calculater_2, "=", calculater - calculater_2)
    elif matematika == 4:
        try:
            calculater = int(input("первое число : "))
            calculater_2 = int(input("второе число : "))
        except ValueError:
            print("надо ввести число цифрами")
            return
        print("решение", calculater, "+", calculater_2, "=", calculater + calculater_2)
    elif matematika == 5:
        try:
            calculater = int(input("основание : "))
            calculater_2 = int(input("степень : "))
        except ValueError:
            print("надо ввести число цифрами")
            return
        print("решение", calculater, "в степени", calculater_2, "=", calculater ** calculater_2)
    elif matematika == 6:
        try:
            calculater = int(input("степень корня : "))
            calculater_2 = int(input("число из которого извлекаем корень : "))
        except ValueError:
            print("надо ввести число цифрами")
            return
        if calculater <= 0:
            print("степень должна быть больше 0")
        elif calculater_2 < 0 and calculater % 2 == 0:
            print("корень чётной степени из отрицательного числа не существует")
        else:
            if calculater_2 < 0:
                resenie = -((-calculater_2) ** (1 / calculater))
            else:
                resenie = calculater_2 ** (1 / calculater)
            print("корень", calculater, "степени из", calculater_2, "=", resenie)
    elif matematika == 7:
        try:
            calculater = int(input("число : "))
        except ValueError:
            print("надо ввести число цифрами")
            return
        if calculater < 0:
            print("квадратный корень из отрицательного числа не существует")
        else:
            print("квадратный корень из числа", calculater, "=", calculater ** 0.5)
    else:
        print("нет такого действия")