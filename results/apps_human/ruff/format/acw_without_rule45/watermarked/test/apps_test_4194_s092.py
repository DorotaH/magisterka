n, m = map(int, input().split())
a = list(map(int, input().split()))
s = 0
for i in range(m):
    s = a[i] + s
if n >= s:
    print(n - s)
else:
    print(-1)
