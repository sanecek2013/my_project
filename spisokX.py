SEIF = "tasks.txt"
spisok = []

def spisoc():
    spisocek = input("введите новую задачу : ").strip()
    if not spisocek:
        print("задача не добавлена")
        return
    prioritet = input("задача (важная = *, обычная = любой другой символ) : ")
    if prioritet == "*":
        prioritet = "важная"         
    else:
        prioritet = "обычная"
    spisok.append([spisocek, False, prioritet])   
    print(spisocek, "задача добавлена")
    print("У вас", len(spisok), "задач(а)")

def seespisok():
    if not spisok:
        print("список пуст")
        return
    i = 0
    for zadanie in spisok:
        if zadanie[1]:
            print("[X]", i, ".", zadanie[0], "-", zadanie[2])
        else:                             
            print("[ ]", i, ".", zadanie[0], "-", zadanie[2])
        i += 1                            

def deletespisok():
    seespisok()
    deletespisocek = input("введите какую задачу хотите удалить : ")
    if not spisok:
        print("список пуст")
        return
    for zadacha in spisok:
        if zadacha[0] == deletespisocek:
            spisok.remove(zadacha)
            print("задача удалена")
            return
    print("нету такой задачи")

def pamyaty():
    try:
        with open(SEIF, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    chasti = line.split(";")
                    if len(chasti) == 3:      
                        text = chasti[0]
                        done = (chasti[1] == "True")
                        prioritet = chasti[2]
                        spisok.append([text, done, prioritet])
    except FileNotFoundError:
        pass

def seif():
    with open(SEIF, "w", encoding="utf-8") as f:
        for zadacha in spisok:
            f.write(zadacha[0] + ";" + str(zadacha[1]) + ";" + zadacha[2] + "\n")

def mark_done(tasks, index):
    if index < 0 or index >= len(tasks):
        print("нет задачи с таким номером")
        return
    tasks[index][1] = True
    print("задача выполнена")
def edit_sadach():
    if not spisok:
        print("список пуст")
        return
    seespisok()
    nomer = input("номер задачи для редактирования : ")
    if not nomer.isdigit():
        print("нужно ввести число")
        return
    index = int(nomer)
    if index < 0 or index >= len(spisok):
        print("нет задачи с таким номером")
        return
    novyi_text = input("новый текст задачи : ").strip()
    if not novyi_text:
        print("текст не изменён (пустой ввод)")
        return
    spisok[index][0] = novyi_text
    print("задача отредактирована")
    seif()