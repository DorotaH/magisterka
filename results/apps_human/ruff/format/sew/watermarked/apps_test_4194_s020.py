n, m = list(map(int, input().split()))
a = list(map(int, input().split()))

ans = n
for i in range(m):
    ans -= a[i]

if not ans < 0:
    print(ans)
else:
    print((-1))
