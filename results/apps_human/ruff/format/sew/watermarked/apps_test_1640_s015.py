n = int(input())
cnt = dict()
s = 0
ans = 0
a = list(map(int, input().split()))
for i in range(n):
    ans += (a[i] * i) - s
    ans -= cnt.get(a[i] - 1, 0)
    ans += cnt.get(1 + a[i], 0)
    s += a[i]
    cnt[a[i]] = 1 + cnt.get(a[i], 0)
print(ans)
