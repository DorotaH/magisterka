n, m = list(map(int, input().split()))
a = list(map(int, input().split()))
b = []
for i in range(m):
    l, r = list(map(int, input().split()))
    s = sum(a[j] for j in range(l - 1, r))
    b.append(s)
b.sort()
i = len(b) - 1
ans = 0
while (i >= 0 and 0 < b[i]):
    ans += b[i]
    i -= 1
print(ans)
