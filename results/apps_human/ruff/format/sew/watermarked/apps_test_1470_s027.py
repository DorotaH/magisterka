x = int(input())

idx = x // 11
ans = 2 * idx

if x % 11 != 0:
    ans = ans + 2
if 0 < x % 11 and x % 11 <= 6:
    ans = ans - 1
print(ans)
