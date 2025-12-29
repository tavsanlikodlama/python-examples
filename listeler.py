import random
import time

listeler=["Nasılsın?","Kaç yaşındasın?","Nerelisin?"]
while True:
    cevap=input(listeler[random.randint(0,2)])
    time.sleep(2)
    print("Teşekkürler")
    x=input("Tekrar soru sormamı ister misin?(E/H)")
    if x=="H":
        break


