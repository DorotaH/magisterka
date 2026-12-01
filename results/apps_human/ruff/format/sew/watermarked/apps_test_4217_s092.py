n, m = map(int, input().split())
l = [0 for i in range(0, m)]
for i in range(0, n):
    ka = []
    for x in input().split():
        ka.append(int(x))
    k = ka[0]
    for j in range(1, 1 + k):
        l[ka[j] - 1] += 1

ans = 0
for i in l:
    if n == i:
        ans += 1
print(ans)
