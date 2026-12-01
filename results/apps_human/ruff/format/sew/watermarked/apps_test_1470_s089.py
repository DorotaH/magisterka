x = int(input())
from math import ceil

ans = x // 11
x -= 11 * ans
ans *= 2
if x > 0:
    if x <= 6:
        ans += 1
    else:
        ans += 2
print(ans)
