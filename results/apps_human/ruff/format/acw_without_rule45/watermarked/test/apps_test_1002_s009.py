n, d = map(int, input().split())
t = list(map(int, input().split()))
sum = 0
for ti in t:
    sum += ti
if sum + 10 * (n - 1) <= d:
    print((d - sum) // 5)
else:
    print(-1)
