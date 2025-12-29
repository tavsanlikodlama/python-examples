import random

def adam_asmaca():
    # 1. Aşama: Kelime Listesi ve Hazırlık
    kelimeler = ["python", "yazılım", "bilgisayar", "programlama", "algoritma", "klavye", "internet"]
    secilen_kelime = random.choice(kelimeler)
    
    # Kelimenin harf sayısı kadar alt tire (_) oluşturuyoruz
    oyun_tahtasi = ["_"] * len(secilen_kelime)
    
    can_hakki = 6
    kullanilan_harfler = []

    print("--- ADAM ASMACA OYUNUNA HOŞ GELDİNİZ ---")
    print(f"Kelime {len(secilen_kelime)} harfli.")

    # 2. Aşama: Oyun Döngüsü
    while can_hakki > 0:
        # Mevcut durumu ekrana yazdır (Örn: p _ t _ o n)
        print("\nKelime: " + " ".join(oyun_tahtasi))
        print(f"Kalan Can: {can_hakki}")
        print(f"Kullanılan Harfler: {', '.join(kullanilan_harfler)}")
        
        # Adamın durumunu çiz
        adam_ciz(can_hakki)

        # Kullanıcıdan harf al
        tahmin = input("Bir harf tahmin et: ").lower()

        # 3. Aşama: Kontroller
        # Geçersiz giriş kontrolü
        if len(tahmin) != 1 or not tahmin.isalpha():
            print(">> Lütfen sadece tek bir harf giriniz!")
            continue
        
        # Zaten söylenmiş harf kontrolü
        if tahmin in kullanilan_harfler:
            print(f">> '{tahmin}' harfini zaten söyledin.")
            continue

        # Harfi kullanılanlara ekle
        kullanilan_harfler.append(tahmin)

        # Tahmin doğru mu yanlış mı?
        if tahmin in secilen_kelime:
            print(f">> Süper! '{tahmin}' harfi kelimede var.")
            
            # Doğru harfi ilgili yerlere yerleştirme
            for index, harf in enumerate(secilen_kelime):
                if harf == tahmin:
                    oyun_tahtasi[index] = tahmin
        else:
            print(f">> Üzgünüm, '{tahmin}' harfi kelimede yok.")
            can_hakki -= 1

        # 4. Aşama: Kazanma/Kaybetme Kontrolü
        if "_" not in oyun_tahtasi:
            print("\n" + "*"*30)
            print(f"TEBRİKLER! Kelimeyi buldun: {secilen_kelime.upper()}")
            print("*"*30)
            break
    
    if can_hakki == 0:
        adam_ciz(0) # Son halini çiz
        print("\n" + "!"*30)
        print("OYUN BİTTİ! Kaybettin.")
        print(f"Doğru kelime şuydu: {secilen_kelime.upper()}")
        print("!"*30)

def adam_ciz(kalan_can):
    """
    Kalan can hakkına göre adamın çizimini ekrana basar.
    """
    asamalar = [  # Son aşama: asılmış adam (can: 0)
                """
                   --------
                   |      |
                   |      O
                   |     /|\\
                   |     / \\
                   |
                """,
                # Can: 1
                """
                   --------
                   |      |
                   |      O
                   |     /|\\
                   |     / 
                   |
                """,
                # Can: 2
                """
                   --------
                   |      |
                   |      O
                   |     /|\\
                   |      
                   |
                """,
                # Can: 3
                """
                   --------
                   |      |
                   |      O
                   |     /|
                   |      
                   |
                """,
                # Can: 4
                """
                   --------
                   |      |
                   |      O
                   |      |
                   |      
                   |
                """,
                # Can: 5
                """
                   --------
                   |      |
                   |      O
                   |    
                   |      
                   |
                """,
                # Can: 6 (Başlangıç)
                """
                   --------
                   |      |
                   |      
                   |    
                   |      
                   |
                """
    ]
    print(asamalar[kalan_can])

# Oyunu Başlat
adam_asmaca()