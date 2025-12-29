arabalar=["Volvo","Audi","Tesla","BMW"]
print(arabalar)
arabalar.append("Togg") #Diziye eleman ekleme.
arabalar.append("Fiat")
arabalar.append("Mercedes") 
arabalar.append("Seat")
print(arabalar)
arabalar.remove("Tesla")#Diziden eleman silme.
print(arabalar)
temp=arabalar[0]#(1)Yer değiştirme
print(arabalar)
arabalar[0]=arabalar[3]#(2)Yer değiştirme
arabalar[3]=temp#(3)Yer değiştirme
print(arabalar)
print(len(arabalar))#Kaç eleman olduğunu gösterir.
print(arabalar[:5])#2:5 2. indexi dahil edip 5'le arasını,:5 5 hariç öncesi,2: 2 dahil sonrasını yazar.
print(arabalar[-1])#Listenin tam tersinden başlar.
arabalar.sort()
print(arabalar)
arabalar.insert(3,"Tesla")
print(arabalar)
arabalar.clear()
print(arabalar)