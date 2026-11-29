n = int(input())
a = list(map(int, input().split()))
for i in range(n):
    a[i] -= i + 1
a.sort()

b = a[n // 2]
ans = sum(abs(a[i] - b) for i in range(n))
print(ans)
