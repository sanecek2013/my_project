import datetime
current_date = datetime.datetime.now()
print("сейчас",current_date - datetime.timedelta())
def data():
    dataproverka = int(input("введите определенное количество дней а мы вам выведем дату : "))
    print("через",dataproverka,"будет",current_date - datetime.timedelta(-dataproverka))
    print(dataproverka,"дней назад было",current_date - datetime.timedelta(+dataproverka))
def calculate():
    matematika = input("выберите (деление,умножение,вычитание,сложение,возведение в степень,извлечение корня,квадратный корень.) : ")
    if matematika.lower() == "деление":
        calculater = int(input("первое число : "))
        calculater_2 = int(input("второе число : "))
        print("решение",calculater,"/",calculater_2,"=",calculater / calculater_2)
    elif matematika.lower() == "умножение":
        calculater = int(input("первое число : "))
        calculater_2 = int(input("второе число : "))
        print("решение",calculater,"*",calculater_2,"=",calculater * calculater_2)
    elif matematika.lower() == "вычитание":
        calculater = int(input("первое число : "))
        calculater_2 = int(input("второе число : "))
        print("решение",calculater,"-",calculater_2,"=",calculater - calculater_2)
    elif matematika.lower() == "сложение":
        calculater = int(input("первое число : "))
        calculater_2 = int(input("второе число : "))
        print("решение",calculater,"+",calculater_2,"=",calculater + calculater_2)
    elif matematika.lower() == "возведение в степень":
        calculater = int(input("основание : "))
        calculater_2 = int(input("степень : "))
        print("решение",calculater,"основание",calculater_2,"степень =",calculater ** calculater_2)
    elif matematika.lower() == "извлечение корня":
        calculater = int(input("степень корня : "))
        calculater_2 = int(input("число из которого извлекаем корень : "))
        if calculater <= 0:
            print("степень должна быть больше 0")
        elif calculater_2 < 0 and calculater % 2 == 0:
            print("корень чётной степени из отрицательного числа не существует")
        else : 
            if calculater_2 < 0:
                resenie = -((-calculater_2) ** (1/calculater))
            else :
                resenie = calculater_2 ** (1/calculater)
            print("корень",calculater,"степень из",calculater_2,"=",resenie)
    elif matematika.lower() == "квадратный корень":
        calculater = int(input("число : "))
        if calculater < 0:
            print("квадратный корень из отрицательного числа не существует")
        else :
            print("квадратный корень из числа",calculater,"=",calculater ** 0.5)