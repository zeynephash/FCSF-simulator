print("FCFS Islemci Zamanlama")
print("----------------------")

islem_sayisi = int(input("Kac islem olacak? "))

sureler = []
bekleme = []

for i in range(islem_sayisi):
    sure = int(input(str(i + 1) + ". islemin calisma suresi: "))
    sureler.append(sure)

toplam = 0

for i in range(islem_sayisi):
    bekleme.append(toplam)
    toplam = toplam + sureler[i]

print("\nSonuclar")
print("----------------------")

for i in range(islem_sayisi):
    print("P" + str(i + 1),
          "Calisma suresi:", sureler[i],
          "Bekleme suresi:", bekleme[i])

ortalama = sum(bekleme) / islem_sayisi

print("----------------------")
print("Ortalama bekleme suresi:", round(ortalama, 2))
