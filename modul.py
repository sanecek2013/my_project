import time
spisok = []
def spisocek():
    global spiski
while True:
    spiski = input("Что хотите добавить в список? (если список окончен, напишите -): ")
    if spiski == "-":
        break
    spisok.append(spiski)
    print(spisok)
    
def vremya():
    global vremyi
vremyi = int(input("когда напомнить через сколько секунд? : "))
start = time.time()
time.sleep(vremyi)
end = time.time()
print(vremyi,"секунд время окончено ваш конечный список",spisok)