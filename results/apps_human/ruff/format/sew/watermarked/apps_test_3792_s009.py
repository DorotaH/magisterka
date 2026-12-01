n, k = map(int, input().split())
s = input()
t = input()
res = ans = 0
for i in range(n):
    res = min((res * 2) - (s[i] == "b") + (t[i] == "b"), k)
    ans += min(1 + res, k)
print(ans)
