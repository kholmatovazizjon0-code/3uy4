talabalar = [("Ali", 85), ("Vali", 92), ("Aziza", 78)]

for ism, ball in talabalar:
    print(f"{ism}: {ball}")

eng_yaxshi_ism = ""
eng_yuqori_ball = 0

for ism, ball in talabalar:
    if ball > eng_yuqori_ball:
        eng_yuqori_ball = ball
        eng_yaxshi_ism = ism

print(f"eng yuqori ball: {eng_yaxshi_ism} ({eng_yuqori_ball})")

jami = 0
for ism, ball in talabalar:
    jami += ball

ortacha = jami / len(talabalar)
print(f"o'rtacha ball: {ortacha:.2f}")