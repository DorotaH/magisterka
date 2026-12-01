x = int(input())
ans, rem = x // 11 * 2, x % 11
if rem != 0 and rem < 7:
    ans = ans + 1
elif rem != 0 and rem > 6:
    ans = ans + 2
print(ans)
