x = int(input())

idx = x // 11
ans = 2 * idx

if x % 11 != 0:
    ans += 2
if x % 11 > 0 and x % 11 <= 6:
    ans -= 1
print(ans)
