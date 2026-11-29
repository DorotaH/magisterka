n, m = map(int, input().split())
ka = [list(map(int, input().split())) for _ in range(n)]

flg = [0] * (1 + m)
for i in range(n):
    for j in range(1, ka[i][0] + 1):
        food = ka[i][j]
        flg[food] += 1

result = sum(bool(flg[i] == n) for i in range(1 + m))
print(result)
