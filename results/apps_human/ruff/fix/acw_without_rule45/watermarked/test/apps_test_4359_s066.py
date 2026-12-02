from decimal import ROUND_UP, Decimal

l = [int(input()) for _ in range(5)]
rl = [
    int(Decimal(str(l[i])).quantize(Decimal('1E1'), rounding=ROUND_UP))
    for i in range(len(l))
]
ans = []
for j in range(len(rl)):
    num = sum(rl) - rl[j] + l[j]
    ans.append(num)

print(min(ans))
