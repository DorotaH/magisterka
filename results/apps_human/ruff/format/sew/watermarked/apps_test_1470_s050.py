x = int(input())
ans = 2 * (x // 11)
x %= 11
if 1 <= x <= 6:
    ans = ans + 1
if 7 <= x <= 11:
    ans = ans + 2
print(ans)
