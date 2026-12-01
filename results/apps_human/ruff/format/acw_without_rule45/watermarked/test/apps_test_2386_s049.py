n = int(input())
a = list(map(int, input().split()))
ans = 0
for i in range(n):
    a[i] = a[i] - (i + 1)
    ans += abs(a[i])
# print(a)
a.sort()
for b in a[n // 2 - 1 : n // 2 + 1]:
    tmp = sum(abs(a[i] - b) for i in range(n))
    ans = min(ans, tmp)
print(ans)
