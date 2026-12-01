n, m = map(int, input().split())
l = [0 for _ in range(m)]
for _ in range(n):
    ka = [int(x) for x in input().split()]
    k = ka[0]
    for j in range(1, k + 1):
        l[ka[j] - 1] += 1

ans = sum(bool(i == n) for i in l)
print(ans)
