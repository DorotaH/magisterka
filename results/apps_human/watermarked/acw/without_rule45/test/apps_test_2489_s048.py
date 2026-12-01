n = int(input())
a = list(map(int, input().split()))

a.sort()
d = {}
for x in a:
    d[x] = d.get(x, 0) + 1

ans = 0
ok = [1] * (1 + 10 ** 6)
for x in list(d.keys()):
    if ok[x]:
        for j in range(2, 1 + (10 ** 6) // x):
            ok[x * j] = 0
        if d[x] == 1:
            ans += 1

print(ans)
