sonlar = [15, 42, 7, 38, 42, 23, 9]

nusxa = sorted(set(sonlar))
if len(nusxa) >= 2:
    print(f"natija: {nusxa[-2]}")
else:
    print("kamida 2 ta har xil son kerak")