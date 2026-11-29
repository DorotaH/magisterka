x = int(input())
ans = 0
ans += (x // 11) * 2
if x % 11 <= 6 and x % 11 != 0:
    ans += 1
elif x % 11 != 0 and x % 11 >= 7:
    ans += 2
print(ans)
