spisok = []
def spisoc():
    spisocek = input("введите новую задачу : ")
    if not spisocek:
        print("задача не добавлена")
        return 
    spisok.append({'text':spisocek,'done':False})
    print("задача добавлена")
def deletespisok():
    deletespisocek = input("введите какую задачу хотите удалить : ")
    for proverka in spisok:
        if proverka["text"] == deletespisocek:
            spisok.remove(proverka)
            print("задача удалена")
            return
    print("нету такой задачи")
def seespisok():
    if not spisok:
        print("список пуст")
        return
    i = 0
    for proverka in spisok:
        if proverka["done"]:
            print("[X]", i, ".", proverka["text"])
        else:
            print("[ ]", i, ".", proverka["text"])
        i += 1
def mark_done(tasks, index):
    if index < 0 or index >= len(tasks):
        print("нет задачи с таким номером")
        return
    tasks[index]["done"] = True
    print("задача выполненна")