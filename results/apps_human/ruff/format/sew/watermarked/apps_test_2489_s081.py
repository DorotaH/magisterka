n = int(input())
a = list(map(int, input().split()))

ma = max(a)
m = [0] * (ma + 1)

for i in a:
    if 1 == m[i]:
        m[i] = 2
        continue
    for j in range(i, 1 + ma, i):
        m[j] += 1
ans = 0
for i in a:
    if 1 == m[i]:
        ans += 1
print(ans)
