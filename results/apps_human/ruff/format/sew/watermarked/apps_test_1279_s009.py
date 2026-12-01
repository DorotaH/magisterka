n, m = map(int, input().split())
a = [int(s) for s in input().split()]
b = [int(s) for s in input().split()]
cnt = cnt1 = 0
for i in range(0, n):
    if 0 == a[i] % 2:
        cnt += 1
for i in range(0, m):
    if 0 == b[i] % 2:
        cnt1 += 1
print(min(cnt, m - cnt1) + min(cnt1, n - cnt))
