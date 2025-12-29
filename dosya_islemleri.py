import os

silinecek = "C:\\Users\\rtyuc\\Desktop\\erdem"

if os.path.exists(silinecek):
    os.rmdir(silinecek)
    print("Klasör silindi.")
else:
    print("Klasör bulunamadı.")
