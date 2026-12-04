import time
from sadachki import *
def timer():
    testtimer = input("хотите таймер с напоминанием задач (да/нет) : ")
    if testtimer.lower() == "да":
        testtimeryes = int(input("через сколько секунд вы хотите чтоб напомнили вам задачи : "))
        time.sleep(testtimeryes)
        print("прошло ровно",testtimeryes,"и напоминаем что у вас такие задачи",spisok)
    else :
        testtimerno = int(input("на сколько секунд вы хотите поставить таймер : "))
        time.sleep(testtimerno)
        print("время вышло",testtimerno,"секунд")
def timerspeed():
    timerspeedgo = int(input("за сколько секунд вы хотите сделать задания : "))
    time.sleep(timerspeedgo)
    print("время вышло прошло", timerspeedgo, "секунд")
    test = input("какие задачи вы успели сделать : ")
    if not test:
        print("нету такой задачи")
        return
    for zadacha in spisok:
        if zadacha["text"] == test:
            spisok.remove(zadacha)
            print("поздравляю остались только такие задачи", spisok)
            return
    print("нету такой задачи")