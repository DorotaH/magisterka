n = int(input())
s = input()
l = 1
while n > l and s[l] == s[l - 1]:
    l = l + 1
r = 1
while n > l and s[-r - 1] == s[-r]:
    r = r + 1
ans = 0
if s[-1] != s[0]:
    ans = l + r + 1
elif l == n:
    ans = n * (1 + n) // 2
else:
    ans = (1 + l) * (1 + r)
ans = ans % 998244353
print(ans)
