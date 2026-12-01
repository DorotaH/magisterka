Value = [int(input()) for _ in range(5)]
amari = list()
for i in range(0, 5):
    if not (Value[i] % 10 == 0):
        amari.append(Value[i] % 10)
    else:
        amari.append(10)
min_amari = [i for i in range(5) if (min(amari) == amari[i])]

ans = 0
for i in range(0, 5):
    if not (i == min_amari[0]):
        ans += Value[i] + 10 - amari[i]
    else:
        ans += 0
ans += Value[min_amari[0]]
print(ans)
