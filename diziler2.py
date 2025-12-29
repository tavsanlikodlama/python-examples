import random
sayilar=[0,0,0,0,0]
u=0
for A in range(5):
    u=random.randint(1,50)
    if u not in sayilar:
        sayilar[A]=u
    else:
        continue
print(sayilar)
sayilar.sort(reverse=False)
print(sayilar)