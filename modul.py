import time
spisok = []
def spisocek():
    global spiski
while spisocek:
    spiski = input("что хотите добавить в список если список окончен напишите - : ")
    spisok.append(spiski)
    if spiski == "-":
        break
    
    print(spisok)
def vremya():
    global vremyi
vremyi = int(input("когда напомнить через сколько секунд? : "))
start = time.time()
time.sleep(vremyi)
end = time.time()
print(vremyi,"секунд время окончено ваш конечный список",spisok)