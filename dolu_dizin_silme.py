import shutil
import os

silinecek = "deneme_klasoru"

if os.path.exists(silinecek):
    shutil.rmtree(silinecek)
    print("Dolu klasör tamamen silindi.")
else:
    print("Klasör bulunamadı.")
