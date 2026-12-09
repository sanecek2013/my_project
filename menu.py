from taimer import *
from spisokX import *
from kalendaryandkalkulater import *
from pogoda import *

pamyaty()

while True:
    print("1 = добавление задачи")
    print("2 = удаление задачи")
    print("3 = просмотр задач")
    print("4 = выход")
    print("5 = таймер")
    print("6 = таймер на скорость выполнения задачи")
    print("7 = калькулятор для примеров")
    print("8 = показать дату через определенное количество дней")
    print("9 = советы по погоде и другое")
    print("10 = список доступных команд")
    print("11 = редактор задач")
    vibor = input("выберите действие : ")

    if vibor == "1":
        spisoc()
        seif()
    elif vibor == "2":
        deletespisok()
        seif()
    elif vibor == "3":
        seespisok()
        if spisok: 
            otvet = input("отметить задачу выполненной? (да/нет) : ")
            if otvet.lower() == "да":
                nomer = input("номер выполненной задачи : ")
                if nomer.isdigit():
                    mark_done(spisok, int(nomer))
                    seif()
                else:
                    print("нужно ввести число")
    elif vibor == "4":
        seif()
        print("до встречи")
        break
    elif vibor == "5":
        timer()
    elif vibor == "6":
        timerspeed()
    elif vibor == "7":
        calculate()
    elif vibor == "8":
        data()
    elif vibor == "9":
        pogoda()
    elif vibor == "10":
        print("доступные команды:")
        print("1 = добавить задачу")
        print("2 = удалить задачу")
        print("3 = посмотреть задачи и отметить выполненные")
        print("4 = выход")
        print("5 = таймер с напоминанием")
        print("6 = таймер на скорость")
        print("7 = калькулятор")
        print("8 = дата через N дней")
        print("9 = совет по погоде")
        print("10 = эта справка")
        print("11 = редактор задач если допустил ошибку")
    elif vibor == "11":
        edit_sadach()
    else:
        print("некорректно попробуйте снова")