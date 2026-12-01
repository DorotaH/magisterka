n, k = map(int, input().split())
a = list()
for i in range(1, min(1 + int(n**0.5), k)):
    if 0 == n % i:
        a.append((i, n // i))
ans = int(1e10)
for i in range(0, len(a)):
    if a[i][0] * k + a[i][1] < ans and a[i][1] < k:
        ans = a[i][0] * k + a[i][1]
    if a[i][1] * k + a[i][0] < ans and a[i][0] < k:
        ans = a[i][1] * k + a[i][0]
print(ans)
