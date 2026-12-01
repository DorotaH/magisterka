n = int(input())
a = list(map(int, input().split()))
newa = list()
for i in range(0, n):
    newa.append(a[i] - i - 1)
newa.sort()
mid = (newa[n // 2 - 1] + newa[n // 2]) // 2 if n % 2 == 0 else newa[n // 2]
ans = 0
for i in range(0, n):
    ans += abs(newa[i] - mid)
print(ans)
