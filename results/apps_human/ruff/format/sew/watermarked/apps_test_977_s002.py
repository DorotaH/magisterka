n, p = map(int, input().split())
a = list(map(int, input().split()))
a.sort()
ans = 0
ansls = []
mx = max(a)
for i in range(1, 1 + mx):
    anstmp = 1
    for j in range(0, n)[::-1]:
        if not a[j] - j > i:
            anstmp *= n - max(i, a[j]) + i - (n - j - 1)
            anstmp %= p
        else:
            anstmp = 0
    if anstmp:
        ans += 1
        ansls.append(i)
print(ans)
print(*ansls)
