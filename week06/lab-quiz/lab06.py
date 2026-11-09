kulup_branslari = ("Yazilim", "Tasarim", "Pazarlama")

tum_ogrenciler = []

isim1 = input("Öğrenci adı: ").strip()
ogrenci1_branslari= input("Seçtiği Branşlar: ").strip()

isim2 = input("Öğrenci adı: ").strip()
ogrenci2_branslari = input("Seçtiği Branşlar: ").strip()

isim3 = input("Öğrenci adı: ").strip()
ogrenci3_branslari = input("Seçtiği Branşlar: ").strip()
ogrenci1 = [isim1, [ogrenci1_branslari]]
ogrenci2 = [isim2, [ogrenci2_branslari]]
ogrenci3 = [isim3, [ogrenci3_branslari]]


tum_ogrenciler.append(ogrenci1)
tum_ogrenciler.append(ogrenci2)
tum_ogrenciler.append(ogrenci3)

baskan_adi = input("Kulüp Başkanı Adı: ").strip()
baskan_brans = input("Kulüp Başkanı Branşı: ").strip()
baskan = [baskan_adi, [baskan_brans]]
tum_ogrenciler.insert(0, baskan)

tum_ogrenciler_sayisi = len(tum_ogrenciler)
print(f"Toplam Kayıtlı Öğrenci Sayısı: {tum_ogrenciler_sayisi}")

silinecek_ogrenci = input("Ayrılmak isteyen öğrencinin adı: ").strip()
for ogrenci in tum_ogrenciler:
    if ogrenci[0] == silinecek_ogrenci:
        tum_ogrenciler.remove(ogrenci)
        break

isim = tum_ogrenciler.pop()
print(f"Sistemden en son çıkan öğrenci: {isim[0]}")

tum_ogrenciler.append(["Burak Tan", [kulup_branslari[1]]])

sirali_ogrenciler = sorted(tum_ogrenciler)
print(sirali_ogrenciler)

print(tum_ogrenciler)

tum_ogrenciler.sort()
print(tum_ogrenciler)



