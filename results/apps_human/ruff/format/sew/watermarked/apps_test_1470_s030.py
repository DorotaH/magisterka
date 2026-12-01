x = int(input())
ans = 2 * (x // 11)
x %= 11
if 0 < x and x < 7:
    ans = ans + 1
elif 0 != x:
    ans = ans + 2
print(ans)
