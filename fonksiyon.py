def cevre(k,u):
    return (k+u)*2

def alan(k,u):
    return k*u

def dikdortgen(k,u):
    c=cevre(k,u)
    a=alan(k,u)
    print("dikdörtgenin çevresi=",c,"alanı=",a)
    

kisa=int(input("kısa kenarı gir:"))
uzun=int(input("uzun kenarı gir:"))
dikdortgen(kisa,uzun)



