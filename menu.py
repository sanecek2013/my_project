from taimer import *
from sadachki import *
from kalendaryandkalkulater import *
while True:
    print("1 = добавление задачи")
    print("2 = удаление задачи")
    print("3 = просмотр задач")
    print("4 = выход")
    print("5 = таймер")
    print("6 = таймер на скорость выполнения задачи")
    print("7 = калькулятор для примеров")
    print("8 = показать дату через определенное количество дней")
    print("9 = отметить выполненную задачу")
    vibor = input("выберите действие : ")
    if vibor == "1":
        spisoc()
    elif vibor == "2":
        deletespisok()
    elif vibor == "3":
        seespisok()
    elif vibor == "4":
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
        seespisok()
        nomer = int(input("номер выполненной задачи : "))
        mark_done(spisok, nomer)  
    else:
        print("некорректно попробуйте снова")