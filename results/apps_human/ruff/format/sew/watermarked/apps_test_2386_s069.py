n = int(input())
a = list(map(int, input().split()))
for i in range(0, n):
    a[i] -= 1 + i
a.sort()

b = a[n // 2] if (n % 2 == 1) else a[n // 2]

ans = 0
for i in range(0, n):
    ans += abs(a[i] - b)

print(ans)
