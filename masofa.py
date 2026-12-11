x = float(input("x ni kiriting: "))
y = float(input("y ni kiriting: "))
nuqta = (x, y)

masofa = (nuqta[0] ** 2 + nuqta[1] ** 2) ** 0.5
print(f"koordinata boshidan masofa: {masofa}")

a, b = nuqta
print(f"unpacking: x = {a}, y = {b}")