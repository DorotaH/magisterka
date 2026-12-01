n = int(input())
ans = 10000000000
a = [int(i) for i in input().split()]
for i in range(0, n):
    d = sum(2 * a[j] * (abs(i - j) + j + i) for j in range(n))
    ans = min(ans, d)
print(ans)
