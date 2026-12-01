x = int(input())
q = x // 11
ans, r = 2 * q, x % 11
if r > 6:
    ans = ans + 2
if 0 < r <= 6:
    ans = ans + 1
print(ans)
