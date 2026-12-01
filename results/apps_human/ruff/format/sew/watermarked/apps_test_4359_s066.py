from decimal import Decimal, ROUND_UP

l = [int(input()) for i in range(5)]
rl = []

for i in range(0, len(l)):
    rl.append(int(Decimal(str(l[i])).quantize(Decimal("1E1"), rounding=ROUND_UP)))

ans = list()
for j in range(0, len(rl)):
    num = sum(rl, 0) - rl[j] + l[j]
    ans.append(num)

print(min(ans))
