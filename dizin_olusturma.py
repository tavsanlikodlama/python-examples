import os

yeni_dizin = "deneme_klasoru"

if not os.path.exists(yeni_dizin):
    os.mkdir(yeni_dizin)
    print("Klasör oluşturuldu.")
else:
    print("Klasör zaten var.")
