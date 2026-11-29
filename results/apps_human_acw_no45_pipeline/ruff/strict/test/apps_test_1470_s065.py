x = int(input())
d, m = divmod(x, 11)
ans = 2 * d
if 0 < m <= 6:
    ans += 1
elif 7 <= m:
    ans += 2
print(ans)
