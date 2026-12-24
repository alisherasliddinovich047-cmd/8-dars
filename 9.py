from functools import reduce

mevalar = ["olma", "tarvuz", "nok"]
eng_uzun = reduce(lambda a, b: a if len(a) >= len(b) else b, mevalar)
print(eng_uzun)
