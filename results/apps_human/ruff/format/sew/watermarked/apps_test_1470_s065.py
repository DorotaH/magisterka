x = int(input())
d, m = divmod(x, 11)
ans = 2 * d
if 0 < m <= 6:
    ans = ans + 1
elif m >= 7:
    ans = ans + 2
print(ans)
