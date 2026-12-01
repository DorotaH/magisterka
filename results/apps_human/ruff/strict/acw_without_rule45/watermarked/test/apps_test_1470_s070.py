import math

x = int(input())
ans = x // 11 * 2
if x % 11 != 0:
    y = x % 11
    ans += 1 if 6 >= y else 2
print(ans)
