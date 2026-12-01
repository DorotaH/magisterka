x, ans = int(input()), 0
if x <= 6:
    ans = 1
elif x <= 11:
    ans = 2
else:
    ans = 2 * (x // 11)
    if 1 <= x % 11 <= 6:
        ans += 1
    elif x % 11 >= 7:
        ans = ans + 2
print(ans)
