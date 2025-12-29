import os

silinecek = "deneme_klasoru"

if os.path.exists(silinecek):
    os.rmdir(silinecek)
    print("Klasör silindi.")
else:
    print("Klasör bulunamadı.")
