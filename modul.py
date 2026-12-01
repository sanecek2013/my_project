import time
spisok = []
def spisoc():
    global spisok
    spisocek = input("введите новую задачу : ")
    if not spisocek:
        print("задача не добавлена")
        return True
    spisok.append(spisocek)
    print("задача добавлена")
def deletespisok():
    deletespisocek = input("введите какую задачу хотите удалить : ")
    if not deletespisocek:
        print("нету такой задачи")
        return True
    if deletespisocek not in spisok:
        print("нету такой задачи")
        return True
    spisok.remove(deletespisocek)
    print("задача удалена")
def seespisok():
    print(spisok)
def timer():
    global testtimer
    testtimer = input("хотите таймер с напоминанием задач (да/нет) : ")
    if testtimer.lower() == "да":
        global testtimeryes
        testtimeryes = int(input("через сколько секунд вы хотите чтоб напомнили вам задачи : "))
        time.sleep(testtimeryes)
        print("прошло ровно",testtimeryes,"и напоминаем что у вас такие задачи",spisok)
    else :
        global testtimerno
        testtimerno = int(input("на сколько секунд вы хотите поставить таймер : "))
        time.sleep(testtimerno)
        print("время вышло",testtimerno,"секунд")
def timerspeed():
    global timerspeedgo
    global test
    timerspeedgo = int(input("за сколько секунд вы хотите сделать задания : "))
    time.sleep(timerspeedgo)
    print("время вышло прошло",timerspeedgo,"секунд")
    test = input("какие задачи вы успели сделать : ")
    if not test:
        print("нету такой задачи")
        return True
    if test not in spisok:
        print("нету такой задачи")
        return True
    spisok.remove(test)
    print("поздравляю остались только такие задачи",spisok)
while True:
    print("1 = добавление задачи")
    print("2 = удаление задачи")
    print("3 = просмотр задач")
    print("4 = выход")
    print("5 = таймер")
    print("6 = таймер на скорость выполнения задачи")
    vibor = int(input("выберите действие : "))
    if vibor == 1:
        spisoc()
    elif vibor == 2:
        deletespisok()
    elif vibor == 3:
        seespisok()
    elif vibor == 4:
        print("до встречи")
        break
    elif vibor == 5:
        timer()
    elif vibor == 6:
        timerspeed()
    else:
        print("некорректно попробуйте снова")