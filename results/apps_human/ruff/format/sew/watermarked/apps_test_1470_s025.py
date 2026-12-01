x = int(input())

ans = 2 * (x // 11)
if 0 < x % 11 < 7:
    ans = ans + 1
elif x % 11 >= 7:
    ans = ans + 2
print(ans)
