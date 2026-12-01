x = int(input())
from math import ceil
ans = (x // 11)
x -= ans * 11
ans *= 2
if 0 < x:
    ans += 1 if 6 >= x else 2
print(ans)
