x = int(input())

ans = 0
ans += 2 * (x // 11)

if x % 11 > 6:
    ans = ans + 2
elif 0 != x % 11:
    ans = ans + 1

print(ans)
