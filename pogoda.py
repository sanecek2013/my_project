from spisokX import *
def pogoda():
    pogodocka = input("какая сегодня погода?(солнечная = 1,дождливая = 2,облачная = 3,снегопадная = 4) : ")
    if pogodocka.lower() == "1":
        pogodaseson = input("какой сейчас сезон года?(зима = 1,лето = 2,весна = 3,осень = 4) : ")
        if pogodaseson.lower() == "1":
            print("советуем одеться не сильно тепло(не сильно теплая куртка,штаны,кофта) отличная погода что бы погулять")
        elif pogodaseson.lower() == "2":
            print("советуем одеться легко(шорты,футболка) отличная погода что бы погулять")
        elif pogodaseson.lower() == "3" or pogodaseson.lower() == "4":
            print("советуем одеть(кофта,штаны) отличная погода что бы погулять")
        else:
            print("что то пошло не так попробуйте снова")
    elif pogodocka.lower() == "2":
        pogodaseson = input("какой сейчас сезон года?(зима = 1,лето = 2,весна = 3,осень = 4) : ")
        if pogodaseson.lower() == "2":
            print("советуем одеться легко но обязательно взять зонт (штаны,футболка)")
            seespisok()
            planidelete = input("какое дело отменяется : ")
            for proverka in spisok:
                if proverka[0] == planidelete:
                    spisok.remove(proverka)
                    print("задача отменена из-за погоды")
                    seif()
                    return
            print("нету такой задачи")
        elif pogodaseson.lower() == "3" or pogodaseson.lower() == "4":
            print("советуем одеть(легкая куртка,штаны) не лучшая погода что бы гулять")
            seespisok()
            planidelete = input("какое дело отменяется : ")
            for proverka in spisok:
                if proverka[0] == planidelete:
                    spisok.remove(proverka)
                    print("задача отменена из-за погоды")
                    seif()
                    return
            print("нету такой задачи")
        elif pogodaseson.lower() == "1":
            print("странно что дождь зимой советуем не выходить из дома так как очень скользко или советуем(зонтик,куртка,кофта,штаны) ужасная погода что бы гулять-*")
            seespisok()
            planidelete = input("какое дело отменяется : ")
            for proverka in spisok:
                if proverka[0] == planidelete:
                    spisok.remove(proverka)
                    print("задача отменена из-за погоды")
                    seif()
                    return
            print("нету такой задачи")
        else:
            print("что то пошло не так попробуйте снова")
    elif pogodocka.lower() == "3":
        pogodaseson = input("какой сейчас сезон года?(зима = 1,лето = 2,весна = 3,осень = 4) : ")
        if pogodaseson.lower() == "1":
            print("советуем одеться теплее(теплая куртка,штаны,кофта) не очень отличная погода что бы погулять")
        elif pogodaseson.lower() == "2":
            print("советуем одеться легко(шорты,не очень теплая кофта) нормальная погода что бы погулять")
        elif pogodaseson.lower() == "3" or pogodaseson.lower() == "4":
            print("советуем одеть(легкая куртка,штаны) нормальная погода что бы погулять")
        else:
            print("что то пошло не так попробуйте снова")
    elif pogodocka.lower() == "4":
        pogodaseson = input("какой сейчас сезон года?(зима = 1,лето = 2,весна = 3,осень = 4) : ")
        if pogodaseson.lower() == "1":
            print("советуем одеться теплo (теплая куртка,теплые штаны,кофта) не советуем гулять")
            seespisok()
            planidelete = input("какое дело отменяется : ")
            for proverka in spisok:
                if proverka[0] == planidelete:
                    spisok.remove(proverka)
                    print("задача отменена из-за погоды")
                    seif()
                    return
            print("нету такой задачи")
        elif pogodaseson.lower() == "3" or pogodaseson.lower() == "4":
            print("советуем одеться потеплее(куртка,штаны,кофта) не советуем гулять")
            seespisok()
            planidelete = input("какое дело отменяется : ")
            for proverka in spisok:
                if proverka[0] == planidelete:
                    spisok.remove(proverka)
                    seif()
                    print("задача отменена из-за погоды")
                    return
            print("нету такой задачи")
        elif pogodaseson.lower() == "2":
            print("странно что снег падает летом но советуем надеть(кофта,штаны) нормальная погода что бы погулять")
            seespisok()
            planidelete = input("какое дело отменяется : ")
            for proverka in spisok:
                if proverka[0] == planidelete:
                    spisok.remove(proverka)
                    seif()
                    print("задача отменена из-за погоды")
                    return
            print("нету такой задачи")
        else:
            print("что то пошло не так попробуйте снова")
    else:
        print("что то пошло не так попробуйте снова")