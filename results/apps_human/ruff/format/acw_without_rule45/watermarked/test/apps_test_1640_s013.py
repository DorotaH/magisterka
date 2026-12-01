n = int(input())
cnt = {}
res = 0
s = 0
a = list(map(int, input().split()))
for i in range(n):
    x = a[i]
    s += x
    cnt[x] = 1 + cnt.get(x, 0)
    res += x * (i + 1 - (cnt.get(x, 0) + cnt.get(x - 1, 0) + cnt.get(1 + x, 0))) - (
        s
        - (
            cnt.get(x, 0) * x
            + (x - 1) * cnt.get(x - 1, 0)
            + (1 + x) * cnt.get(1 + x, 0)
        )
    )
print(res)
