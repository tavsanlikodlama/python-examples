import random


secenekler = ["taş", "kağıt", "makas"]

# 1. Puan değişkenlerini başlangıçta sıfırlıyoruz
oyuncu_puani = 0
bilgisayar_puani = 0 

print("\033[33m╔════════════════════════════════════════════╗")
print("║ ▓▓▓▓▓▓▓▓▓ TAŞ - KAĞIT - MAKAS  ▓▓▓▓▓▓▓▓▓▓▓ ║")
print("╚════════════════════════════════════════════╝\033[0m")
print("Çıkmak ve sonucu görmek için 'q' tuşuna basın.")

while True:
    bilgisayar_secimi = random.choice(secenekler)
    kullanici_secimi = input("Taş, Kağıt, Makas? (Çıkış: q): ").lower()

    # Çıkış kontrolü
    if kullanici_secimi == 'q':
        print("\n--- OYUN BİTTİ ---")
        print(f"Genel Skor -> Sen: {oyuncu_puani} | Bilgisayar: {bilgisayar_puani}")
        
        if oyuncu_puani > bilgisayar_puani:
            print("Tebrikler, oyunun galibi sensin! ")
        elif bilgisayar_puani > oyuncu_puani:
            print("Maalesef, oyunun galibi bilgisayar. ")
        else:
            print("Dostluk kazandı, berabere bitti! ")
        break

    # Geçersiz giriş kontrolü
    if kullanici_secimi not in secenekler:
        print("Lütfen geçerli bir hamle yapın (taş, kağıt, makas).")
        continue

    print("Bilgisayar:", bilgisayar_secimi)

    # 2. Karşılaştırma ve Puan Ekleme
    if kullanici_secimi == bilgisayar_secimi:
        print(">> Berabere!")
    
    elif (kullanici_secimi == "taş" and bilgisayar_secimi == "makas") or \
            (kullanici_secimi == "kağıt" and bilgisayar_secimi == "taş") or \
            (kullanici_secimi == "makas" and bilgisayar_secimi == "kağıt"):
        print(">> Bu turu sen kazandın!")
        oyuncu_puani += 1  # Puanı 1 artırır
        
    else:
        print(" Bu turu bilgisayar kazandı!")
        bilgisayar_puani += 1 # Puanı 1 artırır

    # 3. Güncel Skoru Göster
    print("SKOR: Sen [",oyuncu_puani,"] - [",bilgisayar_puani,"] Bilgisayar")

    