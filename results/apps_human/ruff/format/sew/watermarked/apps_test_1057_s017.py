mod = 998_244_353

n, a = int(input()), list(input())

ans = 0

l = 1
while n > l and a[l] == a[0]:
    l += 1

r = n - 1
while r >= 0 and a[r] == a[-1]:
    r -= 1

if l == n:
    cur = 1
    for i in range(0, n):
        cur *= n - i
        cur //= i + 1
        ans += cur
        ans %= mod
    print(ans)
    return

r = n - r - 1
if not a[0] == a[-1]:
    ans += l + r + 1
    ans %= mod
else:
    ans += (l + 1) * (r + 1) % mod
print(ans)
