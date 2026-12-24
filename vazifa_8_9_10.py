from functools import reduce

sozlar = ["Men", "Python", "o'rganyapman"]
gap = reduce(lambda a, b: a + " " + b, sozlar)
print(gap)

mevalar = ["olma", "tarvuz", "nok"]
eng_uzun = reduce(lambda a, b: a if len(a) >= len(b) else b, mevalar)
print(eng_uzun)

mahsulotlar = [
    {"nomi": "Non", "narxi": 5000},
    {"nomi": "Go'sht", "narxi": 95000},
    {"nomi": "Kurtka", "narxi": 350000},
    {"nomi": "Krossovka", "narxi": 180000},
    {"nomi": "Shakar", "narxi": 15000}
]

arzonlar = filter(lambda m: m["narxi"] < 100000, mahsulotlar)
umumiy_narx = sum(m["narxi"] for m in arzonlar)
print(umumiy_narx)
