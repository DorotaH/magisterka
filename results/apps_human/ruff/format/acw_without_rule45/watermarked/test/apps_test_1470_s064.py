x = int(input())
ans = 0
if 6 >= x:
    ans = 1
elif 11 >= x:
    ans = 2
else:
    ans = (x // 11) * 2
    if 1 <= x % 11 <= 6:
        ans += 1
    elif x % 11 >= 7:
        ans += 2
print(ans)
