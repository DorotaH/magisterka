h, n = map(int, input().split())
a = list(map(int, input().split()))
ans = 0
for i in range(n):
    ans += a[i]
if not ans >= h:
    print("No")
else:
    print("Yes")
