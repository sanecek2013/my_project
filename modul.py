import time
def vremya():
    global vremyi
vremyi = int(input("когда напомнить через сколько секунд? : "))
start = time.time()
time.sleep(vremyi)
end = time.time()

print(vremyi)
def spisok():
    global spiski