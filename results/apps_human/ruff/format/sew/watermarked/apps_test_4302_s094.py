a, ans = list(map(int, input().split())), 0
if not a[0] > a[1]:
    ans += a[1]
    a[1] -= 1
else:
    ans += a[0]
    a[0] -= 1
if not a[0] > a[1]:
    ans += a[1]
else:
    ans += a[0]
print(ans)
