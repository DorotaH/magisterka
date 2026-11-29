n = int(input())
a = list(map(int, input().split()))
ans = 10e9
for i in range(n):
    k = sum((abs(j - i) + j + i) * a[j] * 2 for j in range(n))
    ans = min(k, ans)
print(ans)
