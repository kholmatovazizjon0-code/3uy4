sonlar = [1, 2, 2, 3, 1]

noyob = []
for son in sonlar:
    if son not in noyob:
        noyob.append(son)

print("natija: ", noyob)