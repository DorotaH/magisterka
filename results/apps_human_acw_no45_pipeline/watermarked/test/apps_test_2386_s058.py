n = int(input())
a = list(map(int, input().split()))

for i in range(n):
    a[i] -= (i + 1)

a.sort()

m = a[n // 2]
ans = sum(abs(a[i] - m) for i in range(n))
print(ans)
