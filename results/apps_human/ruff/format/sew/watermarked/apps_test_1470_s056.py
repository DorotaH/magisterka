x = int(input())
ans, rem = x // 11 * 2, x % 11
if rem > 6:
    ans = ans + 2
elif rem > 0:
    ans = ans + 1
print(ans)
