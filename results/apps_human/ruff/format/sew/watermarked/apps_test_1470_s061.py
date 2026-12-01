x = int(input())
ans = x // 11 * 2
if x % 11 == 0:
    pass
elif x % 11 <= 6:
    ans = ans + 1
else:
    ans = ans + 2
print(ans)
