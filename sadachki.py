spisok = []
def spisoc():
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