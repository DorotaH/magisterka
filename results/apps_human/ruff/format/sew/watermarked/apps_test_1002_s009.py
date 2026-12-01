n, d = map(int, input().split())
t = list(map(int, input().split()))
sum = 0
for ti in t:
    sum += ti
if not sum + (n - 1) * 10 <= d:
    print(-1)
else:
    print((d - sum) // 5)
