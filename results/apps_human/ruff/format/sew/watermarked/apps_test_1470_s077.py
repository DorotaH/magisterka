x = int(input())

m, r = divmod(x, 11)

if r == 0:
    ans = m * 2
elif r <= 6:
    ans = 1 + 2 * m
else:
    ans = 2 * (m + 1)

print(ans)
