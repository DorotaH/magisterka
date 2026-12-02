from decimal import ROUND_UP, Decimal

l = [int(input()) for i in range(5)]
rl = []

for i in range(len(l)):
    rl.append(int(Decimal(str(l[i])).quantize(Decimal('1E1'), rounding=ROUND_UP)))

ans = list()
for j in range(len(rl)):
    num=sum(rl, 0)-rl[j]+l[j]
    ans.append(num)

print(min(ans))