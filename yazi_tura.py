import random
import time
import winsound
Para=["Yazı","Tura"]
puan=0
print("\033[33m╔════════════════════════════════════════════╗")
print("║ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ YAZI - TURA  ▓▓▓▓▓▓▓▓▓▓▓▓▓ ║")
print("╚════════════════════════════════════════════╝\033[0m")
while True:
    Bs=random.choice(Para)
    
    print("Yazı-Tura oyununa hoşgeldiniz! Para atılırken lütfen bekleyiniz...")
    time.sleep(random.randint(1,3))
    Ks=input("Yazı mı tura mı?")
    if Ks=="q":
        break
    elif Bs==Ks.capitalize():
        print("\033[042mTebrikler! Doğru bildiniz. Cevap:",Bs,"idi.\033[0m")
        puan=puan+1
        winsound.Beep(1500,500)
    else:
        print("\033[031mÜzgünüm,bilemediniz. Cevap:",Bs,"idi.\033[0m")
        winsound.Beep(500,50)
        winsound.Beep(800,50)
    print("Puanın:",puan)
print("\033[1;31;44m╔════════════╗\033[0m")
print("\033[1;31;44m║ Oyun Bitti ║\033[0m")
print("\033[1;31;44m╚════════════╝\033[0m")