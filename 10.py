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
