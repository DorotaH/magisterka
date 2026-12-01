n = int(input())
p = [int(k) for k in input().split()]

res = None
best = None
for x in range(1, 1 + n):
    cur = sum(
        v * (abs(x - (i + 1)) + i + (x - 1) + x - 1 + i + abs(x - (i + 1)))
        for i, v in enumerate(p)
    )
    if res is None or cur < res:
        res = cur
        best = x
print(res)
