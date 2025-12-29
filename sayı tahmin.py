import random
import time
sayi=random.randint(1,10)
nokta=""
print("Sayı tahmin oyununa hoş geldiniz")
for i in range(5):
    time.sleep(0.5)
    nokta+="."
    print(nokta)
while True:
    girilen=int(input("Tahminini bekliyorum:"))
    if sayi==girilen:
        print("Tebrikler")
        break
    elif sayi>girilen:
        print("Biraz daha büyük sayı girmeyi denemelisin")
    elif sayi<girilen:
        print("Biraz daha küçük sayı girmeyi denemelisin")
    time.sleep(1)