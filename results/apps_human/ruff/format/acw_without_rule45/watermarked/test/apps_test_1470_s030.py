x = int(input())
ans = (x // 11) * 2
x %= 11
if 0 < x and 7 > x:
    ans += 1
elif x != 0:
    ans += 2
print(ans)
