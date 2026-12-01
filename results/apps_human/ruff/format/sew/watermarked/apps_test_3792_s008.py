n, k = map(int, input().split())
a = input()
b = input()
res = ans = 0
for i in range(n):
    res = min((res * 2) + (b[i] == "b") - (a[i] == "b"), k)
    ans += min(1 + res, k)
print(ans)
