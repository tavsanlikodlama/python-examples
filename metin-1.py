metin=input("Bir metin giriniz:")
yeniMetin=""
u=len(metin)
for i in range(u):
    if i%2==0:
        yeniMetin+=metin[i].upper()
    else:
        yeniMetin+=metin[i].lower()
print(yeniMetin)
