import  sys
n, m, d = list(map(int, input().split()))
c = list(map(int, input().split()))

cur = 0
for  p in  range(m):
    cur += d
    cur += c[p] - 1
if cur < 1 + n - d:
    print('NO')
    return
res, cur = [0] * n, n - 1
for  p in  range(m - 1, -1, -1):
    for  j in  range(c[p]):
        res[cur]=p + 1
        cur = cur - 1
cur = 0
while cur < 1 + n:
    cur += d
    if  cur>=n + 1:
        break
    if  res[cur - 1] == 0:
        idx = -1
        for  j in  range(cur, len(res)):
            if 0 != res[j]:
                idx = j
                break
        cnt = 1
        for  j in  range(1 + idx, len(res)):
            if res[j] == res[idx]:
                cnt += 1
        num = res[idx]
        for  j in  range(0, cnt):
            res[cur + j - 1] = num
            res[idx + j] = 0
    while cur < len(res) and res[cur] > 0:
        cur = cur + 1
print("YES")
print(' '.join(str(x) for x in res))
        