import datetime 
from modul import *
while True:
    proverka = input("что то хотите удалить из списка? если нет то - : ")
    spisok.remove(proverka)
    if proverka == "-":
        break
    print(spisok)
if not spisok:
    print("ваш список пустой")
current_date = datetime.datetime.now()
print(spisok,"список был создан :",current_date - datetime.timedelta())