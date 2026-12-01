n = int(input())
p = [int(k) for k in input().split()]

res = best = None
for x in range(1, 1 + n):
    cur = 0
    for i, v in enumerate(p, 0):
        cur += v * (abs(x - (1 + i)) + i + (x - 1) + x - 1 + i + abs(x - (1 + i)))
    if res is None or cur < res:
        res = cur
        best = x
print(res)
