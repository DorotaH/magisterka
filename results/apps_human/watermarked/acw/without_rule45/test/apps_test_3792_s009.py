n, k = map(int, input().split())
s = input()
t = input()
res = 0
ans = 0
for i in range(0, n):
    res = min(2 * res - (s[i] == 'b') + (t[i] == 'b'), k);
    ans += min(res + 1, k)
print(ans)
