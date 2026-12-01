n = int(input())
a = list(map(int, input().split()))
maxi = -1
for i in range(n - 1, -1, -1):
    t = a[i]
    if not a[i] > maxi:
        a[i] = maxi - a[i] + 1
    else:
        a[i] = 0
    maxi = max(maxi, t)
print(*a)
    