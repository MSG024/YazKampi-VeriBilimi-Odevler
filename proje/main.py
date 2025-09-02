import statistics
import random

kitaplar = [
    {"isim": "Veri Bilimi 101", "yazar": "Ali", "tur": "Bilim", "satis": 1200, "yil": 2021},
    {"isim": "Python ile Yapay Zeka", "yazar": "Ayşe", "tur": "Bilim", "satis": 950, "yil": 2020},
    {"isim": "İstatistik Temelleri", "yazar": "Ali", "tur": "Akademik", "satis": 700, "yil": 2019},
    {"isim": "Makine Öğrenmesi", "yazar": "Can", "tur": "Bilim", "satis": 1800, "yil": 2022},
    {"isim": "Veri Görselleştirme", "yazar": "Deniz", "tur": "Sanat", "satis": 400, "yil": 2018},
    {"isim": "Matematiksel Modelleme", "yazar": "Ali", "tur": "Akademik", "satis": 1500, "yil": 2021},
    {"isim": "Bilgi Toplumu", "yazar": "Ayşe", "tur": "Sosyal", "satis": 600, "yil": 2022}
]

def en_cok_satan(kitaplar):
    """En çok satan kitabı döndürür."""
    return max(kitaplar, key=lambda k: k["satis"])

def yazar_satislari(kitaplar):
    """Her yazarın toplam satışını döndürür."""
    toplam = {}
    for k in kitaplar:
        toplam[k["yazar"]] = toplam.get(k["yazar"], 0) + k["satis"]
    return toplam

turler = set(k["tur"] for k in kitaplar)


cok_satan_kitaplar = [k["isim"] for k in kitaplar if k["satis"] > 1000]

sonraki_kitaplar = list(filter(lambda k: k["yil"] > 2020, kitaplar))

artirilmis_satislar = list(map(lambda k: k["satis"]*1.1, kitaplar))

sirali_kitaplar = sorted(kitaplar, key=lambda k: k["satis"], reverse=True)


satislar = [k["satis"] for k in kitaplar]
ortalama_satis = statistics.mean(satislar)
standart_sapma = statistics.stdev(satislar)


tur_satis = {}
for k in kitaplar:
    tur_satis[k["tur"]] = tur_satis.get(k["tur"], 0) + k["satis"]
    en_cok_satan_tur = max(tur_satis, key=tur_satis.get)

train_size = int(len(kitaplar) * 0.7)
train_set = random.sample(kitaplar, train_size)
test_set = [k for k in kitaplar if k not in train_set]

train_yazar_satis = yazar_satislari(train_set)
train_yazar_ortalama = {y: s / sum(1 for k in train_set if k["yazar"] == y)
                         for y, s in train_yazar_satis.items()}

test_ustunde_satislar = [k["isim"] for k in test_set
                         if k["satis"] > train_yazar_ortalama.get(k["yazar"], 0)]

print("En çok satan kitap:", en_cok_satan(kitaplar)["isim"])
print("Yazar satışları:", yazar_satislari(kitaplar))
print("Kitap türleri:", turler)
print("1000'den fazla satan kitaplar:", cok_satan_kitaplar)
print("Ortalama satış:", round(ortalama_satis, 1))
print("Standart sapma:", round(standart_sapma, 1))
print("En çok satan tür:", en_cok_satan_tur)
print("2020 sonrası çıkan kitaplar:", [k["isim"] for k in sonraki_kitaplar])
print("Satışları %10 artırılmış liste:", [round(s) for s in artirilmis_satislar])
print("Satışa göre sıralanmış kitaplar:", [k["isim"] for k in sirali_kitaplar])
print("Train set:", [k["isim"] for k in train_set])
print("Test set:", [k["isim"] for k in test_set])
print("Test setinde ortalamanın üzerinde satan kitaplar:", test_ustunde_satislar)
