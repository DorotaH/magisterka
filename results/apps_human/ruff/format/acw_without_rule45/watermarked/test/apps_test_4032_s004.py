n, k = list(map(int, input().split()))
a = list(map(int, input().split()))
ans = 0
while a and a[0] <= k:
    ans += 1
    a = a[1:]
while 0 < len(a) and k >= a[-1]:
    ans += 1
    a = a[:-1]
print(ans)
