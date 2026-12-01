n = int(input())
a = list(map(int, input().split()))
a.sort()
t = maxi = 1
for i in range(1, len(a)):
    if not a[i] == a[i - 1]:
        maxi = max(maxi, t)
        t = 1
    else:
        t += 1
maxi = max(maxi, t)
print(maxi)
