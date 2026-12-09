import time
from spisokX import *

def timer():
    testtimer = input("хотите таймер с напоминанием задач (да/нет) : ")
    if testtimer.lower() == "да":
        try:
            testtimeryes = int(input("через сколько секунд вы хотите чтоб напомнили вам задачи : "))
        except ValueError:
            print("надо ввести число цифрами")
            return
        for i in range(testtimeryes, 0, -1):
            print("Осталось:", i, "сек")
            time.sleep(1)
        print("прошло ровно", testtimeryes, "и напоминаем что у вас такие задачи", spisok)
    else:
        try:
            testtimerno = int(input("на сколько секунд вы хотите поставить таймер : "))
        except ValueError:
            print("надо ввести число цифрами")
            return
        for i in range(testtimerno, 0, -1):      # ← ИСПРАВЛЕНО: testtimerno, а не testtimeryes
            print("Осталось:", i, "сек")
            time.sleep(1)
        print("время вышло", testtimerno, "секунд")

def timerspeed():
    try:
        timerspeedgo = int(input("за сколько секунд вы хотите сделать задания : "))
    except ValueError:
        print("надо ввести число цифрами")
        return
    time.sleep(timerspeedgo)
    print("время вышло прошло", timerspeedgo, "секунд")
    test = input("какие задачи вы успели сделать : ")
    if not test:
        print("нету такой задачи")
        return
    for zadacha in spisok:
        if zadacha[0] == test:                   # ← ИСПРАВЛЕНО: zadacha[0], а не ["text"]
            spisok.remove(zadacha)
            print("поздравляю остались только такие задачи", spisok)
            seif()
            return
    print("нету такой задачи")