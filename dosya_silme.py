import os

dosya = "deneme.txt"

if os.path.exists(dosya):
    os.remove(dosya)
    print("Dosya silindi.")
else:
    print("Dosya bulunamadı.")
