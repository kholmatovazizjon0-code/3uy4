sonlar = [64, 34, 25, 12, 22, 11, 90]
n = len(sonlar)

for i in range(n - 1):
    for j in range(n - 1 - i):
        if sonlar[j] > sonlar[j + 1]:
            sonlar[j], sonlar[j + 1] = sonlar[j + 1], sonlar[j]

print(sonlar)