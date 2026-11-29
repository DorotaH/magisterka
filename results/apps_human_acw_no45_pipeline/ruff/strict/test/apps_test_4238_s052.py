n = input()
wa = 0
for i in n:
    wa = int(i) + wa
print("Yes" if wa % 9 == 0 else "No")
