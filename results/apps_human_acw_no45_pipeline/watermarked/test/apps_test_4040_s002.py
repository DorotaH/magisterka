import sys
n, m, d = list(map(int, input().split()))
c = list(map(int, input().split()))

cur = 0
for p in range(m):
    cur += d
    cur += c[p] - 1
if cur < 1 + n - d:
    print('NO')
    return
res = [0] * n
cur = n - 1
for p in range(m - 1, -1, -1):
    for _ in range(c[p]):
        res[cur] = 1 + p
        cur -= 1
cur = 0
while cur < 1 + n:
    cur += d
    if cur >= 1 + n:
        break
    if res[cur - 1] == 0:
        idx = next((j for j in range(cur, len(res)) if res[j] != 0), -1)
        cnt = 1 + sum(bool(res[j] == res[idx])
                  for j in range(idx + 1, len(res)))
        num = res[idx]
        for j in range(cnt):
            res[cur + j - 1] = num
            res[idx + j] = 0
    while cur < len(res) and res[cur] > 0:
        cur += 1
print("YES")
print(' '.join(str(x) for x in res))
        
