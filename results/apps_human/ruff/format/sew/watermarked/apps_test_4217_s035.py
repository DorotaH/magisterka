n, m = list(map(int, input().split()))
KA = []
for _ in range(n):
    KA.append(list(map(int, input().split())))

cnt = [0] * m
for ka in KA:
    for a in ka[1:]:
        cnt[a - 1] += 1

ans = 0
for i in cnt:
    if n == i:
        ans += 1
print(ans)
