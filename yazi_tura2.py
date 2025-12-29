import random

def renkli_baslik(metin):
    return f"\033[1;35m{metin}\033[0m"  # Parlak magenta

def animasyonlu_yazi(metin, renk="\033[93m"):
    import sys, time
    for harf in metin:
        sys.stdout.write(renk + harf + "\033[0m")
        sys.stdout.flush()
        time.sleep(0.03)
    print()

def yazitura():
    animasyonlu_yazi("\n\n========= YAZI TURA OYUNU =========", "\033[1;36m")
    oyuncu = input("\033[1;33mYazı mı (Y) Tura mı (T) seçmek istersiniz? \033[0m").strip().lower()
    while oyuncu not in ('y', 't'):
        oyuncu = input("Lütfen sadece 'Y' (Yazı) ya da 'T' (Tura) giriniz: ").strip().lower()
    secim = 'Yazı' if oyuncu == 'y' else 'Tura'
    diger = 'Tura' if secim == 'Yazı' else 'Yazı'
    print(f"\033[1;36mSiz: {secim}\033[0m, Bilgisayar: {diger}")
    animasyonlu_yazi("Paraaaa havada dönüyor...", "\033[1;32m")
    simgeler = {"Yazı":"(YAZI) \033[1;35m◉\033[0m", "Tura":"(TURA) \033[1;37m⬤\033[0m"}
    for _ in range(10):
        import time; time.sleep(0.1)
        print(random.choice([simgeler["Yazı"], simgeler["Tura"]]), end='\r', flush=True)
    print()
    sonuc = random.choice(["Yazı", "Tura"])
    print(f"\033[1;35mSonuç: {simgeler[sonuc]}\033[0m")
    if secim == sonuc:
        animasyonlu_yazi("Tebrikler, kazandınız! 🥳", "\033[1;32m")
    else:
        animasyonlu_yazi("Üzgünüm, kaybettiniz! 😔", "\033[1;31m")

if __name__ == "__main__":
    yazitura()
