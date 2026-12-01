n, m = map(int, input().split())
ka = []
for _ in range(n):
    ka.append(list(map(int, input().split())))

flg = [0] * (m + 1)
for i in range(0, n):
    for j in range(1, 1 + ka[i][0]):
        food = ka[i][j]
        flg[food] += 1

result = 0
for i in range(0, m + 1):
    if n == flg[i]:
        result += 1
print(result)
